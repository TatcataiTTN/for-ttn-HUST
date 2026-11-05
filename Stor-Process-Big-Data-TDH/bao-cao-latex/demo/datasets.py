# -*- coding: utf-8 -*-
"""Nạp các luồng dữ liệu thật dùng cho thí nghiệm chọn ngưỡng. Mỗi luồng gồm:
  x: số nguyên không âm (thuộc tính chia), y: nhãn trong [0, 1] (0/1 với phân loại, chuẩn hoá về [0,1] với hồi quy),
  thứ tự bản ghi giữ nguyên như trong nguồn gốc (không xáo trộn) nên luồng KHÔNG i.i.d.
Dữ liệu tải qua scikit-learn (lần đầu cần mạng), lưu cache trong data/sk."""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "data", "sk")


class Stream:
    def __init__(self, key, title, source, x_name, y_name, x, y, kind, ordering):
        self.key, self.title, self.source, self.x_name, self.y_name = key, title, source, x_name, y_name
        self.x = np.asarray(x, dtype=np.int64)
        self.y = np.asarray(y, dtype=np.float64)
        self.kind, self.ordering = kind, ordering         # kind: "phân loại" | "hồi quy"
        self.m = len(self.x)
        self.N = 1 << max(1, int(self.x.max()).bit_length())    # miền [0, N)
        self.xs, inv = np.unique(self.x, return_inverse=True)   # các giá trị phân biệt (sắp xếp)
        self.D = len(self.xs)
        cnt = np.bincount(inv, minlength=self.D).astype(float)
        sy = np.bincount(inv, weights=self.y, minlength=self.D)
        sq = np.bincount(inv, weights=self.y ** 2, minlength=self.D)
        self.pA, self.pB, self.pC = np.cumsum(cnt), np.cumsum(sy), np.cumsum(sq)   # tổng tiền tố trên giá trị phân biệt
        self.tA, self.tB, self.tC = self.pA[-1], self.pB[-1], self.pC[-1]

    # --- hàm lỗi chính xác trên toàn luồng, cho mảng ngưỡng j (j = -1: không chia)
    def loss(self, j):
        j = np.atleast_1d(np.asarray(j))
        idx = np.searchsorted(self.xs, j, side="right")          # số giá trị phân biệt <= j
        a = np.where(idx > 0, self.pA[np.maximum(idx - 1, 0)], 0.0)
        b = np.where(idx > 0, self.pB[np.maximum(idx - 1, 0)], 0.0)
        c = np.where(idx > 0, self.pC[np.maximum(idx - 1, 0)], 0.0)
        return (self._sse(a, b, c) + self._sse(self.tA - a, self.tB - b, self.tC - c)) / self.m

    @staticmethod
    def _sse(n, s, q):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(n > 0, q - s * s / np.where(n > 0, n, 1), 0.0)

    def curve(self):
        """L(j) tại mọi giá trị phân biệt (và 'không chia')."""
        js = np.concatenate([[-1], self.xs])
        return js, self.loss(js)

    def optimum(self):
        js, L = self.curve()
        i = int(np.argmin(L))
        return int(js[i]), float(L[i]), float(L[0])             # j*, OPT, L không chia


def _kdd():
    from sklearn.datasets import fetch_kddcup99
    f = fetch_kddcup99(percent10=True, as_frame=True, data_home=os.path.join(HERE, "data", "kdd_cache")).frame
    return Stream("kdd", "KDD Cup 99 (lưu lượng mạng)", "UCI KDD Cup 1999, bản 10%", "src_bytes", "tấn công = 1",
                  f["src_bytes"].astype(np.int64).clip(0, (1 << 30) - 1).values,
                  (f["labels"].astype(str) != "normal.").astype(float).values, "phân loại", "theo thời gian ghi")


def _cov(col, key, title):
    from sklearn.datasets import fetch_covtype
    f = fetch_covtype(as_frame=True, data_home=CACHE).frame
    return Stream(key, title, "UCI Covertype (Roosevelt National Forest)", col, "Cover_Type = 2",
                  f[col].astype(np.int64).clip(lower=0).values, (f["Cover_Type"] == 2).astype(float).values,
                  "phân loại", "theo vị trí địa lý")


def _elec():
    from sklearn.datasets import fetch_openml
    f = fetch_openml(data_id=151, as_frame=True, data_home=CACHE, parser="auto").frame
    return Stream("elec", "Electricity (giá điện NSW)", "OpenML 151 (Harries 1999)", "nswdemand (x 10 000)", "giá tăng = 1",
                  (f["nswdemand"].astype(float) * 1e4).round().astype(np.int64).values,
                  (f["class"].astype(str) == "UP").astype(float).values, "phân loại", "theo thời gian (30 phút)")


def _air():
    from sklearn.datasets import fetch_openml
    f = fetch_openml(data_id=1169, as_frame=True, data_home=CACHE, parser="auto").frame
    return Stream("air", "Airlines (chuyến bay Mỹ)", "OpenML 1169 (Ikonomovska)", "Time (phút trong ngày)", "trễ chuyến = 1",
                  f["Time"].astype(np.int64).values, (f["Delay"].astype(str) == "1").astype(float).values,
                  "phân loại", "theo thời gian khởi hành")


def _cal():
    from sklearn.datasets import fetch_california_housing
    f = fetch_california_housing(as_frame=True, data_home=CACHE).frame
    y = f["MedHouseVal"].values
    return Stream("cal", "California Housing (giá nhà)", "Pace & Barry 1997 (điều tra dân số 1990)", "MedInc (x 10 000)", "giá nhà chuẩn hoá",
                  (f["MedInc"] * 1e4).round().astype(np.int64).values, (y - y.min()) / (y.max() - y.min()),
                  "hồi quy", "theo khối điều tra")


def load_all():
    """Sáu luồng thật. Trả về dict có thứ tự."""
    streams = [_kdd(), _cov("Elevation", "cov_elev", "Covertype: độ cao"),
               _cov("Horizontal_Distance_To_Fire_Points", "cov_fire", "Covertype: khoảng cách tới điểm cháy"),
               _elec(), _air(), _cal()]
    return {s.key: s for s in streams}


def load_text():
    from sklearn.datasets import fetch_20newsgroups
    d = fetch_20newsgroups(subset="train", data_home=CACHE, remove=("headers", "footers", "quotes"))
    return d.data
