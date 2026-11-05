# -*- coding: utf-8 -*-
"""Cài đặt numpy của các thuật toán chọn ngưỡng để chạy nhiều lần lặp trên luồng cỡ nửa triệu bản ghi.
Mọi hàm nhận một Stream (datasets.py) và trả về (j_hat, số ô nhớ, số giây). Chênh lỗi được đo bằng hàm lỗi CHÍNH XÁC trên toàn luồng.
Cùng ý tưởng với split_algos.py (bản Python thuần dùng để đối chiếu với vét cạn); tham số do người cài đặt chọn."""
import math, time
import numpy as np

P = (1 << 31) - 1                                             # số nguyên tố cho băm phổ quát (a*key < 2^62, vừa int64)


def _segment_best(st, S, mem, t0):
    """Cho tập ứng viên S (đã sắp xếp, không trùng): đếm chính xác (n, s, q) từng đoạn rồi chọn ngưỡng tốt nhất (lượt 2)."""
    S = np.asarray(S, dtype=np.int64)
    seg = np.searchsorted(S, st.x, side="left")               # đoạn có cận trên S[seg] >= x
    A = np.bincount(seg, minlength=len(S) + 1).astype(float)
    B = np.bincount(seg, weights=st.y, minlength=len(S) + 1)
    C = np.bincount(seg, weights=st.y ** 2, minlength=len(S) + 1)
    a, b, c = np.cumsum(A)[:-1], np.cumsum(B)[:-1], np.cumsum(C)[:-1]
    L = (st._sse(a, b, c) + st._sse(A.sum() - a, B.sum() - b, C.sum() - c)) / st.m
    i = int(np.argmin(L))
    return int(S[i]), mem, time.time() - t0


def _cands(sample_x, N):
    return np.unique(np.concatenate([[-1, N - 1], sample_x, sample_x - 1]))


def exact(st, **_):
    """Chính xác 1 lượt: gom (A, B, C) theo từng giá trị x phân biệt rồi quét tiền tố. Tính cả lượt đọc toàn luồng."""
    t0 = time.time()
    xs, inv = np.unique(st.x, return_inverse=True)
    A = np.bincount(inv).astype(float); B = np.bincount(inv, weights=st.y); C = np.bincount(inv, weights=st.y ** 2)
    a, b, c = np.cumsum(A), np.cumsum(B), np.cumsum(C)
    L = (st._sse(a, b, c) + st._sse(a[-1] - a, b[-1] - b, c[-1] - c)) / st.m
    return int(xs[int(np.argmin(L))]), 3 * len(xs), time.time() - t0


def two_pass(st, k, rng, **_):
    """Lượt 1: lấy mẫu k điểm đều (kết quả của reservoir); ứng viên = {x, x-1}; lượt 2: đếm chính xác theo đoạn."""
    t0 = time.time()
    sample = st.x[rng.choice(st.m, size=min(k, st.m), replace=False)]
    S = _cands(sample, st.N)
    return _segment_best(st, S, 3 * len(S) + k, t0)


def sample_only(st, k, rng, **_):
    """Chỉ dùng mẫu: chọn ngưỡng tốt nhất trên k điểm được lấy mẫu, không đếm lại toàn luồng (1 lượt, bộ nhớ k)."""
    t0 = time.time()
    idx = rng.choice(st.m, size=min(k, st.m), replace=False)
    sub = Stream_like(st.x[idx], st.y[idx])
    return sub.best_j(), 2 * k, time.time() - t0


class Stream_like:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def best_j(self):
        o = np.argsort(self.x, kind="stable")
        x, y = self.x[o], self.y[o]
        n = len(x)
        cs, cq = np.cumsum(y), np.cumsum(y ** 2)
        i = np.arange(1, n + 1)
        left = cq - cs ** 2 / i
        r_n = n - i
        with np.errstate(divide="ignore", invalid="ignore"):
            right = np.where(r_n > 0, (cq[-1] - cq) - (cs[-1] - cs) ** 2 / np.where(r_n > 0, r_n, 1), 0.0)
        L = left + right
        # chỉ xét vị trí cuối của mỗi nhóm giá trị bằng nhau
        last = np.r_[x[1:] != x[:-1], True]
        L = np.where(last, L, np.inf)
        return int(x[int(np.argmin(L))])


def hist_equal_width(st, B, **_):
    """Histogram bề rộng bằng nhau (cần biết trước min, max): B ngăn, đếm chính xác theo ngăn, ứng viên = biên ngăn."""
    t0 = time.time()
    edges = np.unique(np.round(np.linspace(0, st.N - 1, B + 1)).astype(np.int64))
    S = np.unique(np.concatenate([[-1], edges[1:]]))
    return _segment_best(st, S, 3 * len(S), t0)


def hist_quantile(st, B, rng, **_):
    """Histogram cùng tần suất kiểu XGBoost/LightGBM: B-1 phân vị của một mẫu 20B điểm làm biên ngăn, rồi đếm chính xác."""
    t0 = time.time()
    k = min(20 * B, st.m)
    sample = np.sort(st.x[rng.choice(st.m, size=k, replace=False)])
    q = sample[np.minimum(((np.arange(1, B) / B) * k).astype(int), k - 1)]
    S = np.unique(np.concatenate([[-1, st.N - 1], q]))
    return _segment_best(st, S, 3 * len(S) + k, t0)


class DyadicCM:
    """Count-Min trên mọi mức dyadic, cập nhật và truy vấn đều vector hoá. Không bao giờ ước lượng thấp hơn giá trị thật."""

    def __init__(self, N, w, d, rng):
        self.L = int(math.log2(N)) + 1
        self.w, self.d = w, d
        self.a = rng.integers(1, P, size=(self.L, d), dtype=np.int64)
        self.b = rng.integers(0, P, size=(self.L, d), dtype=np.int64)
        self.T = np.zeros((self.L, d, w))

    def _h(self, l, r, key):
        return ((self.a[l, r] * key + self.b[l, r]) % P) % self.w

    def update(self, x, v):
        for l in range(self.L):
            key = x >> l
            for r in range(self.d):
                self.T[l, r] += np.bincount(self._h(l, r, key), weights=v, minlength=self.w)

    def _est(self, l, key):
        return np.min([self.T[l, r][self._h(l, r, key)] for r in range(self.d)], axis=0)

    def range_sum(self, lo, hi):
        lo, hi = lo.astype(np.int64).copy(), hi.astype(np.int64).copy()
        tot = np.zeros(len(lo))
        alive = np.ones(len(lo), dtype=bool)                  # truy vấn đã xong thì không được sống lại sau khi dịch bit
        for l in range(self.L + 1):
            alive &= lo <= hi
            act = alive
            if not act.any():
                break
            m1 = act & ((lo & 1) == 1)
            if m1.any():
                tot[m1] += self._est(min(l, self.L - 1), lo[m1]); lo[m1] += 1
            m2 = act & ((hi & 1) == 0)
            if m2.any():
                tot[m2] += self._est(min(l, self.L - 1), hi[m2]); hi[m2] -= 1
            lo >>= 1; hi >>= 1
        return tot

    def memory(self):
        return self.L * self.w * self.d


def one_pass_cm(st, k, w, rng, d=4, **_):
    """1 lượt: mẫu reservoir chọn ứng viên + ba sketch Count-Min cho (x,1), (x,y), (x,y^2); ước lượng SSE từng phía."""
    t0 = time.time()
    sample = st.x[rng.choice(st.m, size=min(k, st.m), replace=False)]
    S = _cands(sample, st.N)
    sk = [DyadicCM(st.N, w, d, rng) for _ in range(3)]
    for s, v in zip(sk, (np.ones(st.m), st.y, st.y ** 2)):
        s.update(st.x, v)
    lo = np.zeros(len(S), dtype=np.int64)
    # ngưỡng j: trái [0, j], phải [j+1, N-1]; j = -1 nghĩa là không chia
    left = [s.range_sum(np.zeros(len(S), dtype=np.int64), np.maximum(S, 0)) * (S >= 0) for s in sk]
    right = [s.range_sum(np.maximum(S + 1, 0), np.full(len(S), st.N - 1)) for s in sk]
    beta_m = 1e-3 * st.m

    def sse_hat(n, s, q):
        return np.where(n > 0, q - s * s / (n + beta_m), 0.0)

    L = (sse_hat(*left) + sse_hat(*right)) / st.m
    j = int(S[int(np.argmin(L))])
    return j, 3 * sk[0].memory() + k, time.time() - t0


def mpc(st, machines, rng, C=1.0):
    """Mô phỏng MPC: sắp xếp phân tán, mỗi máy lấy mẫu với xác suất p, trung tâm chọn ứng viên, mỗi máy đếm cục bộ theo đoạn ứng viên.
    Trả về (j_hat, bộ nhớ lớn nhất của một máy, số giây, tin nhắn lớn nhất một máy gửi về trung tâm)."""
    t0 = time.time()
    order = np.argsort(st.x, kind="stable")
    xs, ys = st.x[order], st.y[order]
    per = math.ceil(st.m / machines)
    p = min(1.0, C * math.log(max(st.N, 2)) / math.sqrt(st.m))
    pick = rng.random(st.m) < p
    sample = xs[pick]
    S = _cands(sample, st.N)
    seg = np.searchsorted(S, xs, side="left")
    shard = np.arange(st.m) // per
    key = shard * (len(S) + 1) + seg
    uniq = np.unique(key)
    msg = np.bincount(uniq // (len(S) + 1), minlength=machines).max()           # số đoạn khác rỗng của máy nặng nhất
    A = np.bincount(seg, minlength=len(S) + 1).astype(float)
    B = np.bincount(seg, weights=ys, minlength=len(S) + 1)
    Q = np.bincount(seg, weights=ys ** 2, minlength=len(S) + 1)
    a, b, c = np.cumsum(A)[:-1], np.cumsum(B)[:-1], np.cumsum(Q)[:-1]
    L = (st._sse(a, b, c) + st._sse(A.sum() - a, B.sum() - b, Q.sum() - c)) / st.m
    mem_machine = per + int(msg) + len(sample) // machines
    return int(S[int(np.argmin(L))]), mem_machine, time.time() - t0, int(msg), len(S), len(sample)
