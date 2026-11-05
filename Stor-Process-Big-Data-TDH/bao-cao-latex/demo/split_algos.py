# -*- coding: utf-8 -*-
"""Chọn ngưỡng chia cây quyết định trên luồng dữ liệu (streaming) và trên cụm song song (MPC).

Cài đặt lại, ở mức minh hoạ, các ý chính của ba bài báo của thầy Tạ Duy Hoàng:
  [P1] Finding Decision Tree Splits in Streaming and Massively Parallel Models (arXiv:2403.19867v1)
  [P2] Constructing Decision Trees from Data Streams (arXiv:2403.19867v4)
  [P3] Nearly Optimal Bounds for Computing Decision Tree Splits in Data Streams (arXiv:2604.20394v2)
Hằng số, tham số và cách chọn ứng viên là của người cài đặt (dựa trên phần mô tả trong bài), không phải mã gốc của tác giả.

Quy ước: x nguyên trong [0, N-1] (đã rời rạc hoá), nhãn y thực trong [0, M] (hồi quy) hoặc {-1, +1} (phân loại).
Ngưỡng j chia luồng thành {x <= j} và {x > j}, j trong [-1, N-1] (j = -1 hoặc N-1 nghĩa là không chia).
"""
import math, random
from collections import defaultdict


# ------------------------------------------------------------------ hàm lỗi
def sse(n, s, q):
    """Tổng bình phương lệch của một đoạn có n điểm, tổng nhãn s, tổng bình phương nhãn q: q - s^2/n."""
    return q - s * s / n if n > 0 else 0.0


def l_mse_from_moments(left, right, m):
    return (sse(*left) + sse(*right)) / m


def brute_force_loss(points, j, kind="mse"):
    """Tính L(j) trực tiếp từ định nghĩa (dùng để kiểm chứng)."""
    m = len(points)
    L = [y for x, y in points if x <= j]
    R = [y for x, y in points if x > j]
    if kind == "mse":
        def part(a):
            if not a:
                return 0.0
            mu = sum(a) / len(a)
            return sum((v - mu) ** 2 for v in a)
        return (part(L) + part(R)) / m
    if kind == "mis":
        def part(a):
            pos = sum(1 for v in a if v > 0)
            return min(pos, len(a) - pos)
        return (part(L) + part(R)) / m
    if kind == "gini":
        def part(a):
            if not a:
                return 0.0
            p = sum(1 for v in a if v > 0) / len(a)
            return len(a) * (1 - p * p - (1 - p) ** 2)
        return (part(L) + part(R)) / m
    raise ValueError(kind)


# ------------------------------------------------------------------ [P1/P2] thuật toán chính xác 1 lượt
class ExactOnePass:
    """Với mỗi giá trị x phân biệt lưu ba số A_x = đếm, B_x = tổng y, C_x = tổng y^2.
    Bộ nhớ Õ(D), D = số giá trị x phân biệt; mỗi điểm đến tốn O(1); thứ tự đến không ảnh hưởng."""

    def __init__(self):
        self.A = defaultdict(int)
        self.B = defaultdict(float)
        self.C = defaultdict(float)
        self.m = 0

    def update(self, x, y):
        self.A[x] += 1
        self.B[x] += y
        self.C[x] += y * y
        self.m += 1

    def memory(self):
        return 3 * len(self.A)

    def scan(self):
        """Hậu xử lý O(D): tổng tiền tố rồi tính L(j) cho mọi ngưỡng j là giá trị x xuất hiện (và j = không chia)."""
        xs = sorted(self.A)
        totA, totB, totC = sum(self.A.values()), sum(self.B.values()), sum(self.C.values())
        a = b = c = 0.0
        out = [(xs[0] - 1, l_mse_from_moments((0, 0, 0), (totA, totB, totC), self.m))]
        for x in xs:
            a += self.A[x]; b += self.B[x]; c += self.C[x]
            out.append((x, l_mse_from_moments((a, b, c), (totA - a, totB - b, totC - c), self.m)))
        return out

    def best(self):
        return min(self.scan(), key=lambda t: (t[1], t[0]))


# ------------------------------------------------------------------ lấy mẫu reservoir
class Reservoir:
    def __init__(self, k, rng):
        self.k, self.rng, self.n, self.items = k, rng, 0, []

    def add(self, v):
        self.n += 1
        if len(self.items) < self.k:
            self.items.append(v)
        else:
            r = self.rng.randrange(self.n)
            if r < self.k:
                self.items[r] = v


def candidates_from_sample(sample_x, N):
    """Tập ứng viên S = {biên} U {x, x-1 : x trong mẫu}: giữa hai ứng viên liền kề chỉ còn ít điểm."""
    s = {-1, N - 1}
    for x in sample_x:
        s.add(x)
        s.add(x - 1)
    return sorted(v for v in s if -1 <= v <= N - 1)


# ------------------------------------------------------------------ [P2] 2 lượt: mẫu chọn ứng viên rồi đếm chính xác
def two_pass(points, N, k_sample, seed=0):
    rng = random.Random(seed)
    res = Reservoir(k_sample, rng)
    for x, _ in points:                      # lượt 1: lấy mẫu
        res.add(x)
    S = candidates_from_sample(res.items, N)
    # lượt 2: với mỗi đoạn (S[i], S[i+1]] cộng n, s, q
    seg = [[0, 0.0, 0.0] for _ in range(len(S) + 1)]
    import bisect
    for x, y in points:
        i = bisect.bisect_left(S, x)         # x thuộc đoạn có cận trên S[i] (S[i] >= x)
        seg[i][0] += 1; seg[i][1] += y; seg[i][2] += y * y
    tot = [sum(s[t] for s in seg) for t in range(3)]
    m = len(points)
    best, a, b, c = None, 0.0, 0.0, 0.0
    for idx, j in enumerate(S):
        a += seg[idx][0]; b += seg[idx][1]; c += seg[idx][2]
        loss = l_mse_from_moments((a, b, c), (tot[0] - a, tot[1] - b, tot[2] - c), m)
        if best is None or loss < best[1]:
            best = (j, loss)
    memory = len(S) * 3 + res.k
    return best, memory, len(S)


# ------------------------------------------------------------------ Count-Min có truy vấn khoảng (dyadic)
class DyadicCountMin:
    """Count-Min sketch trên mọi mức dyadic: một khoảng [lo, hi] được tách thành tối đa 2*log2(N) khối dyadic,
    mỗi khối tra một sketch. Ước lượng không bao giờ thấp hơn giá trị thật khi mọi cập nhật không âm."""

    P = (1 << 61) - 1

    def __init__(self, N, width, depth, seed=1):
        rng = random.Random(seed)
        self.levels = max(1, math.ceil(math.log2(max(N, 2)))) + 1
        self.w, self.d = width, depth
        self.ab = [[(rng.randrange(1, self.P), rng.randrange(self.P)) for _ in range(depth)] for _ in range(self.levels)]
        self.t = [[[0.0] * width for _ in range(depth)] for _ in range(self.levels)]

    def _h(self, lvl, r, key):
        a, b = self.ab[lvl][r]
        return ((a * key + b) % self.P) % self.w

    def update(self, x, v):
        for lvl in range(self.levels):
            key = x >> lvl
            for r in range(self.d):
                self.t[lvl][r][self._h(lvl, r, key)] += v

    def _est(self, lvl, key):
        return min(self.t[lvl][r][self._h(lvl, r, key)] for r in range(self.d))

    def range_sum(self, lo, hi):
        """Ước lượng tổng trên khoảng [lo, hi] (đóng, nguyên không âm)."""
        if hi < lo:
            return 0.0
        total, lvl = 0.0, 0
        while lo <= hi:
            if lo & 1:
                total += self._est(lvl, lo); lo += 1
            if not (hi & 1):
                total += self._est(lvl, hi); hi -= 1
            lo >>= 1; hi >>= 1; lvl += 1
        return total

    def memory(self):
        return self.levels * self.w * self.d


# ------------------------------------------------------------------ [P3] 1 lượt: reservoir + Count-Min ba luồng
def one_pass_countmin(points, N, k_sample, width, depth, beta_frac=1e-3, seed=0):
    """Lượt duy nhất: giữ mẫu reservoir để chọn ứng viên, đồng thời đưa mỗi điểm vào ba sketch cho các luồng
    (x,1), (x,y), (x,y^2). Sau luồng, ước lượng n, s, q cho mọi khoảng và chọn ngưỡng có L ước lượng nhỏ nhất.
    Mẫu số của SSE được cộng beta_frac*m để phép chia không nhảy vọt khi n ước lượng gần 0."""
    rng = random.Random(seed)
    res = Reservoir(k_sample, rng)
    cmn = DyadicCountMin(N, width, depth, seed + 1)
    cms = DyadicCountMin(N, width, depth, seed + 2)
    cmq = DyadicCountMin(N, width, depth, seed + 3)
    for x, y in points:
        res.add(x)
        cmn.update(x, 1.0); cms.update(x, y); cmq.update(x, y * y)
    m = len(points)
    S = candidates_from_sample(res.items, N)

    def sse_hat(lo, hi):
        n, s, q = cmn.range_sum(lo, hi), cms.range_sum(lo, hi), cmq.range_sum(lo, hi)
        return q - s * s / (n + beta_frac * m) if n > 0 else 0.0

    best = None
    for j in S:
        loss_hat = (sse_hat(0, j) + sse_hat(j + 1, N - 1)) / m
        if best is None or loss_hat < best[1]:
            best = (j, loss_hat)
    memory = 3 * cmn.memory() + res.k
    return best, memory, len(S)


# ------------------------------------------------------------------ [P1/P2] MPC: sắp xếp, mẫu, ứng viên, đếm cục bộ
def mpc_split(points, N, seed=0, C=1.0):
    """Mô phỏng thuật toán MPC với sqrt(m) máy, mỗi máy giữ ~sqrt(m) điểm. Đếm vòng giao tiếp logic:
      vòng 1: sắp xếp theo x (O(1) vòng trong lý thuyết MPC), mỗi máy giữ một đoạn liên tiếp
      vòng 2: mỗi máy gửi mẫu về máy trung tâm (xác suất C*log N / sqrt(m))
      vòng 3: trung tâm chọn ứng viên, phát cho mọi máy; mỗi máy tính (n, s, q) cục bộ theo từng đoạn ứng viên và gửi về
      vòng 4: trung tâm cộng các đoạn, chọn ngưỡng tốt nhất."""
    import bisect
    rng = random.Random(seed)
    m = len(points)
    P = sorted(points)
    machines = max(1, math.isqrt(m))
    per = math.ceil(m / machines)
    shards = [P[i:i + per] for i in range(0, m, per)]
    p = min(1.0, C * math.log(max(N, 2)) / math.sqrt(m))
    sample = [x for sh in shards for x, _ in sh if rng.random() < p]       # vòng 2
    S = candidates_from_sample(sample, N)                                   # trung tâm
    msgs = []
    tot = [0, 0.0, 0.0]
    seg = [[0, 0.0, 0.0] for _ in range(len(S) + 1)]
    for sh in shards:                                                       # vòng 3: mỗi máy chỉ gửi các đoạn có điểm
        local = defaultdict(lambda: [0, 0.0, 0.0])
        for x, y in sh:
            i = bisect.bisect_left(S, x)
            t = local[i]; t[0] += 1; t[1] += y; t[2] += y * y
        msgs.append(len(local))
        for i, t in local.items():
            for z in range(3):
                seg[i][z] += t[z]
    tot = [sum(s[z] for s in seg) for z in range(3)]
    best, a, b, c = None, 0.0, 0.0, 0.0
    for idx, j in enumerate(S):                                             # vòng 4
        a += seg[idx][0]; b += seg[idx][1]; c += seg[idx][2]
        loss = l_mse_from_moments((a, b, c), (tot[0] - a, tot[1] - b, tot[2] - c), m)
        if best is None or loss < best[1]:
            best = (j, loss)
    info = dict(machines=machines, per_machine=per, sample=len(sample), candidates=len(S),
                max_msg=max(msgs), rounds=4)
    return best, info


# ------------------------------------------------------------------ đồng nhất thức Gini = 2 * MSE (nhãn 0/1)
def gini_equals_two_mse(points_pm1):
    """points_pm1: [(x, y)] với y trong {-1,+1}. Trả về sai lệch lớn nhất |L_Gini(j) - 2 L_MSE(j)| trên mọi ngưỡng."""
    z = [(x, (y + 1) / 2) for x, y in points_pm1]
    worst = 0.0
    for j in sorted({x for x, _ in points_pm1}):
        g = brute_force_loss(points_pm1, j, "gini")
        e = brute_force_loss(z, j, "mse")
        worst = max(worst, abs(g - 2 * e))
    return worst


# ------------------------------------------------------------------ cận dưới: dựng luồng từ bài toán Index
def index_instance(z, i, B, T):
    """Alice giữ bit z_1..z_n, Bob hỏi bit i (1-based). Luồng gồm: khối B điểm tại x = 2k nhãn z_k (k = 1..n)
    và hai khối mỏ neo của Bob: T điểm nhãn 0 tại x = 2i-1, T điểm nhãn 1 tại x = 2i+1."""
    pts = []
    for k, bit in enumerate(z, start=1):
        pts += [(2 * k, float(bit))] * B
    pts += [(2 * i - 1, 0.0)] * T + [(2 * i + 1, 1.0)] * T
    return pts


def index_gap(z, i, B, T):
    """Hai ngưỡng cạnh tranh j- = 2i-1 và j+ = 2i. Trả về L(j-), L(j+); bit z_i quyết định ngưỡng nào thắng."""
    pts = index_instance(z, i, B, T)
    return brute_force_loss(pts, 2 * i - 1), brute_force_loss(pts, 2 * i)
