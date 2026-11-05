# -*- coding: utf-8 -*-
"""Chạy toàn bộ demo của báo cáo: ghi bảng LaTeX vào ../generated, hình PDF vào ../figures/demo,
dữ liệu vào data/, nhật ký vào results/. Chạy:  python3 run_all.py   (cần numpy, pandas, matplotlib, scikit-learn)
Mọi số liệu trong báo cáo ở chương Demo đều do file này sinh ra (hạt giống ngẫu nhiên cố định)."""
import json, math, os, random, time
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes, load_breast_cancer

import hadoop_sim as H
import split_algos as S

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, "..", "generated")
FIG = os.path.join(HERE, "..", "figures", "demo")
DATA = os.path.join(HERE, "data")
RES = os.path.join(HERE, "results")
for d in (GEN, FIG, DATA, RES):
    os.makedirs(d, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 8,
                     "ytick.labelsize": 8, "legend.fontsize": 8, "axes.grid": True, "grid.alpha": .3, "figure.dpi": 150,
                     "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
LOG = []
R = {}                                    # kết quả tổng hợp (ghi ra summary.json)


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print(s)


def tex_escape(s):
    return str(s).replace("_", r"\_").replace("%", r"\%").replace("&", r"\&").replace("#", r"\#")



import re as _re
def vn(raw):
    """Định dạng số kiểu Việt Nam: dấu phẩy thập phân, khoảng trắng mỏng phân nghìn; danh sách ngăn bằng dấu chấm phẩy."""
    s = str(raw)
    if "$" in s:
        return s
    if s.startswith("{'") or s.startswith('{"'):
        s = _re.sub(r"[{}']", "", s)
    if s.startswith("[") and s.endswith("]"):
        return "; ".join(vn(x.strip()) for x in s[1:-1].split(","))
    s = s.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&").replace("#", r"\#")
    def conv(m):
        t = m.group(0); neg = t.startswith("-"); t = t.lstrip("-")
        if _re.fullmatch(r"[1-9]\d{0,2}(,\d{3})+(\.\d+)?", t):
            ip, _, fp = t.partition("."); t = ip.replace(",", r"\,") + ("," + fp if fp.strip("0") else "")
        elif _re.fullmatch(r"\d+\.\d+", t):
            ip, _, fp = t.partition("."); t = ip + ("," + fp if fp.strip("0") else "")
        elif _re.fullmatch(r"\d{5,}", t):
            t = _re.sub(r"(?<=\d)(?=(\d{3})+$)", r"\\,", t)
        return ("-" if neg else "") + t
    return _re.sub(r"-?\d[\d,]*(?:\.\d+)?", conv, s)


def write_table(name, head, rows, align=None, caption_note=None):
    align = align or "l" + "r" * (len(head) - 1)
    lines = [r"\begin{tabular}{@{}" + align + r"@{}}", r"\toprule",
             " & ".join(r"\textbf{" + tex_escape(h) + "}" for h in head) + r" \\", r"\midrule"]
    for r in rows:
        cells = [vn(c) for c in r]
        cells[0] = "{" + cells[0] + "}"          # tránh [ ở đầu hàng bị hiểu là tham số của \\
        lines.append(" & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    with open(os.path.join(GEN, name + ".tex"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def num(x, d=4):
    return f"{x:.{d}f}".replace(".", "{,}") if False else f"{x:.{d}f}"


rng = random.Random(2026)
np.random.seed(2026)

# ====================================================================== dữ liệu
dia = load_diabetes(as_frame=True)
bc = load_breast_cancer(as_frame=True)
dia.frame.to_csv(os.path.join(DATA, "diabetes.csv"), index=False)
bc.frame[["mean radius", "mean texture", "target"]].to_csv(os.path.join(DATA, "breast_cancer_subset.csv"), index=False)
corpus = dia.DESCR + "\n" + bc.DESCR
open(os.path.join(DATA, "corpus.txt"), "w", encoding="utf-8").write(corpus)

n_tx = 4000
cust = [f"C{int(min(60, abs(np.random.zipf(1.6))))+0:03d}" for _ in range(n_tx)]           # phân phối lệch (Zipf)
acct = [f"A{rng.randrange(100, 140)}" for _ in range(n_tx)]
tx = pd.DataFrame({
    "transaction_id": [f"T{i+1:05d}" for i in range(n_tx)],
    "account_id": acct,
    "customer_id": cust,
    "type": [rng.choice(["deposit", "withdrawal"]) for _ in range(n_tx)],
    "amount": [round(rng.uniform(5, 500), 1) for _ in range(n_tx)],
    "timestamp": pd.date_range("2023-01-01", periods=n_tx, freq="37min").astype(str),
})
tx.to_csv(os.path.join(DATA, "transactions.csv"), index=False)
log(f"[dữ liệu] diabetes {dia.frame.shape}, breast_cancer {bc.frame.shape}, corpus {len(corpus.split())} từ, transactions {tx.shape}")

# ====================================================================== 1. HDFS
file_mb, block_mb, nodes, rep, failed = 1000, 128, 6, 3, 2
blocks = H.hdfs_split_blocks(file_mb, block_mb)
placement, load = H.hdfs_place_blocks(blocks, nodes, rep)
placement2, events = H.hdfs_node_failure(placement, nodes, failed)
load2 = [0] * nodes
for ns in placement2:
    for n in ns:
        load2[n] += 1
assert all(len(set(p)) == rep for p in placement2)
log(f"[HDFS] tệp {file_mb} MB, block {block_mb} MB -> {len(blocks)} block {blocks}; {nodes} DataNode, nhân bản {rep}")
log(f"[HDFS] tải mỗi DataNode: {load}; sau khi DN{failed} hỏng: {load2}; số sự kiện tái nhân bản: {len(events)}")
write_table("hdfs_placement", ["Block", "MB", "Trước khi hỏng", f"Sau khi DN{failed} hỏng"],
            [[f"B{b+1}", blocks[b], ", ".join(f"DN{n}" for n in placement[b]), ", ".join(f"DN{n}" for n in placement2[b])]
             for b in range(len(blocks))], "lrll")
write_table("hdfs_events", ["Block", "Từ", "Sang"],
            [[f"B{b+1}", f"DN{a}", f"DN{c}"] for b, a, c in events], "lll")
fig, ax = plt.subplots(figsize=(5.2, 2.6))
xs = np.arange(nodes)
ax.bar(xs - .2, load, .4, label="Trước khi hỏng", color="#003366")
ax.bar(xs + .2, load2, .4, label=f"Sau khi DN{failed} hỏng", color="#ce1628")
ax.set_xticks(xs); ax.set_xticklabels([f"DN{i}" for i in xs]); ax.set_ylabel("Số bản sao block giữ")
ax.legend(frameon=False); fig.savefig(os.path.join(FIG, "hdfs_load.pdf")); plt.close(fig)
R["hdfs"] = dict(blocks=len(blocks), load=load, load_after=load2, events=len(events),
                 physical_gb=len(blocks) * rep * block_mb / 1024)

# ====================================================================== 2. MapReduce WordCount
t0 = time.time()
res_c, sent_c, total_words, red_load = H.mapreduce_wordcount(corpus, 4, 3, True)
res_n, sent_n, _, _ = H.mapreduce_wordcount(corpus, 4, 3, False)
assert res_c == res_n
from collections import Counter
assert res_c == dict(Counter(H.tokenize(corpus)))
top = sorted(res_c.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
log(f"[WordCount] {total_words} từ, {len(res_c)} từ phân biệt; cặp qua mạng: không combiner {sent_n}, có combiner {sent_c} "
    f"(giảm {100*(1-sent_c/sent_n):.1f}%); tải reducer {red_load}")
write_table("wordcount_top", ["Từ", "Số lần"], [[w, c] for w, c in top], "lr")
write_table("wordcount_shuffle", ["Cấu hình", "Cặp qua mạng", "Tỉ lệ"],
            [["Không Combiner", sent_n, "100%"],
             ["Có Combiner", sent_c, f"{100*sent_c/sent_n:.1f}%"]], "lrr")
R["wordcount"] = dict(words=total_words, distinct=len(res_c), sent_no=sent_n, sent_comb=sent_c, reducer_load=red_load)

# ====================================================================== 3. Câu 7 và Câu 10 (group-by-sum)
rows = tx.to_dict("records")
by_cust = H.mapreduce_groupby_sum(rows, "customer_id", "amount")
signed = [dict(r, signed=r["amount"] if r["type"] == "deposit" else -r["amount"]) for r in rows]
bal = H.mapreduce_groupby_sum(signed, "account_id", "signed")
ref1 = tx.groupby("customer_id")["amount"].sum()
ref2 = pd.Series({a: g.apply(lambda r: r.amount if r.type == "deposit" else -r.amount, axis=1).sum()
                  for a, g in tx.groupby("account_id")})
assert all(abs(by_cust[k] - ref1[k]) < 1e-6 for k in by_cust) and all(abs(bal[k] - ref2[k]) < 1e-6 for k in bal)
top_c = sorted(by_cust.items(), key=lambda kv: -kv[1])[:5]
log(f"[Câu 7] {len(by_cust)} customer; top: {top_c[:3]}; [Câu 10] {len(bal)} account; mẫu: {list(bal.items())[:3]} (khớp pandas)")
write_table("q7_top", ["customer_id", "Doanh số", "Số đơn"],
            [[k, f"{v:,.1f}", int((tx.customer_id == k).sum())] for k, v in top_c], "lrr")
write_table("q10_sample", ["account_id", "Số dư"], [[k, f"{v:,.1f}"] for k, v in list(bal.items())[:6]], "lr")
cnt = tx.customer_id.value_counts()
R["groupby"] = dict(customers=len(by_cust), accounts=len(bal), top_customer=top_c[0][0],
                    top_customer_share=float(cnt.iloc[0] / n_tx))

# ====================================================================== 4. YARN
cases = [(30, [8, 14, 20]), (30, [8, 20, 25]), (10, [20, 20, 20]), (100, [10, 20])]
write_table("yarn_cases", ["Tổng", "Yêu cầu", "Max-min"],
            [[t, str(d), str([round(a, 2) for a in H.progressive_filling(t, d)])] for t, d in cases], "rll")
log("[YARN] " + "; ".join(f"{t} {d} -> {[round(a,2) for a in H.progressive_filling(t,d)]}" for t, d in cases))

# ====================================================================== 5. Sqoop
keys = [int(c[1:]) * 1000 + rng.randrange(1000) for c in cust]                      # khoá lệch theo Zipf
b_rng, c_rng = H.sqoop_split_range(keys, 4)
c_rows = [len(keys) // 4] * 4
log(f"[Sqoop] chia khoảng khoá 4 mapper: {c_rng}; chia đều số dòng: {c_rows}")
write_table("sqoop_split", ["Mapper", "Khoảng khoá", "Số dòng", "Chia theo dòng"],
            [[f"Map-{i+1}", f"[{b_rng[i][0]:.0f}, {b_rng[i][1]:.0f})", c_rng[i], c_rows[i]] for i in range(4)], "llrr")
fig, ax = plt.subplots(figsize=(5.2, 2.5))
ax.bar(np.arange(4) - .2, c_rng, .4, label="Chia đều khoảng khoá (Sqoop mặc định)", color="#ce1628")
ax.bar(np.arange(4) + .2, c_rows, .4, label="Chia đều số dòng", color="#003366")
ax.set_xticks(range(4)); ax.set_xticklabels([f"Map-{i+1}" for i in range(4)]); ax.set_ylabel("Số dòng")
ax.legend(frameon=False, fontsize=7); fig.savefig(os.path.join(FIG, "sqoop_skew.pdf")); plt.close(fig)
R["sqoop"] = dict(range_split=c_rng, slowest_ratio=max(c_rng) / (len(keys) / 4))

# ====================================================================== 6. HBase
users = [f"u{rng.randrange(1000, 9999)}" for _ in range(3000)]
seq_keys = [f"{20260115000000 + i}_{u}" for i, u in enumerate(users)]                   # khoá bắt đầu bằng thời gian
sal_keys = [H.salted_key(u, 20260115000000 + i, 4) for i, u in enumerate(users)]
sp_seq = [seq_keys[len(seq_keys) // 4], seq_keys[len(seq_keys) // 2], seq_keys[3 * len(seq_keys) // 4]]
cnt_seq_new = H.hbase_region_counts(seq_keys[2250:], 4, sp_seq)                          # 750 lần ghi mới nhất
sp_sal = ["1_", "2_", "3_"]
cnt_sal_new = H.hbase_region_counts(sal_keys[2250:], 4, sp_sal)
log(f"[HBase] 750 lần ghi mới nhất vào 4 region: khoá thời gian {cnt_seq_new}; khoá có salt {cnt_sal_new}")
write_table("hbase_hotspot", ["Row key", "R0", "R1", "R2", "R3"],
            [["timestamp_userid", *cnt_seq_new], ["salt (K = 4)", *cnt_sal_new]], "lrrrr")
R["hbase"] = dict(seq=cnt_seq_new, salted=cnt_sal_new)

# ====================================================================== 7. Kafka
tr = H.kafka_trace(3, 10, 7, 6)
write_table("kafka_lag", ["Batch", "Log-end", "Commit", "Lag"],
            [[t, le[0], c[0], lg[0]] for t, le, c, lg in tr], "rrrr")
log("[Kafka] lag mỗi partition qua 6 batch: " + str([lg[0] for *_, lg in tr]))
fig, ax = plt.subplots(figsize=(5.2, 2.4))
ax.plot([t for t, *_ in tr], [lg[0] for *_, lg in tr], "o-", color="#ce1628", label="Lag (sản xuất 10, tiêu thụ 7)")
tr2 = H.kafka_trace(3, 10, 10, 6)
ax.plot([t for t, *_ in tr2], [lg[0] for *_, lg in tr2], "s--", color="#003366", label="Lag (sản xuất 10, tiêu thụ 10)")
ax.set_xlabel("Batch"); ax.set_ylabel("Lag mỗi partition"); ax.legend(frameon=False, fontsize=7)
fig.savefig(os.path.join(FIG, "kafka_lag.pdf")); plt.close(fig)
R["kafka"] = dict(lag=[lg[0] for *_, lg in tr])

# ====================================================================== 8. ZooKeeper và Oozie
zn = {"A": 7, "B": 5, "C": 9, "D": 11}
l0 = H.zk_elect(zn)
zn1, l1 = H.zk_failover(zn, l0)
zn2, l2 = H.zk_failover(zn1, l1)
log(f"[ZooKeeper] leader {l0} -> {l1} -> {l2}")
write_table("zk_election", ["Bước", "znode còn sống", "Leader"],
            [["Ban đầu", str(zn), l0], [f"{l0} chết", str(zn1), l1], [f"{l1} chết", str(zn2), l2]], "lll")
dag = [("Sqoop import", []), ("Hive làm sạch", ["Sqoop import"]), ("MapReduce tổng hợp", ["Hive làm sạch"]),
       ("Gửi email", ["MapReduce tổng hợp"])]
runs = {f: H.oozie_run(dag, f) for f in (None, "Hive làm sạch")}
write_table("oozie_dag", ["Nút", "Bình thường", "Hive lỗi"],
            [[n, dict(runs[None])[n], dict(runs["Hive làm sạch"])[n]] for n, _ in dag], "lll")
R["zk_oozie"] = dict(leaders=[l0, l1, l2], oozie_failed=runs["Hive làm sạch"])

# ====================================================================== 9. Chọn ngưỡng chia: tập nhỏ (diabetes, bmi)
d = dia.frame
N0 = 64
lo, hi = d.bmi.min(), d.bmi.max()
xs0 = ((d.bmi - lo) / (hi - lo) * (N0 - 1)).round().astype(int).tolist()
ys0 = ((d.target - d.target.min()) / (d.target.max() - d.target.min())).tolist()
pts0 = list(zip(xs0, ys0))
e0 = S.ExactOnePass()
for x, y in pts0:
    e0.update(x, y)
scan0 = e0.scan()
best0 = e0.best()
for j, l in scan0[:: max(1, len(scan0) // 12)]:
    assert abs(l - S.brute_force_loss(pts0, j)) < 1e-9
log(f"[Chọn ngưỡng/diabetes] m={len(pts0)}, N={N0}, D={len(e0.A)}; ngưỡng tốt nhất j={best0[0]}, L={best0[1]:.5f}; "
    f"không chia L={scan0[0][1]:.5f}; bộ nhớ chính xác {e0.memory()} ô")
thr_bmi = lo + (best0[0] + 0.5) / (N0 - 1) * (hi - lo)
write_table("diabetes_split", ["Ngưỡng j", "L(j) (MSE chuẩn hoá)"],
            [[j, f"{l:.5f}"] for j, l in sorted(scan0, key=lambda t: t[1])[:5]], "rr")
R["diabetes_small"] = dict(m=len(pts0), N=N0, best_j=best0[0], best_L=best0[1], no_split_L=scan0[0][1],
                           bmi_threshold=float(thr_bmi))

# ====================================================================== 10. Chọn ngưỡng trên luồng mạng thật cỡ lớn (KDD Cup 99)
# x = src_bytes (số byte client gửi, đuôi rất nặng), nhãn z = 1 nếu là tấn công, 0 nếu bình thường.
# Thứ tự bản ghi giữ nguyên như trong tệp gốc (không xáo trộn), nên luồng không i.i.d.
from sklearn.datasets import fetch_kddcup99
kdd = fetch_kddcup99(percent10=True, as_frame=True, data_home=os.path.join(DATA, "kdd_cache")).frame
N1 = 1 << 30                                           # src_bytes lớn nhất 693 triệu < 2^30
xk = kdd["src_bytes"].astype(np.int64).clip(0, N1 - 1).values
zk = (kdd["labels"].astype(str) != "normal.").astype(float).values
m1 = len(xk)
pts1 = list(zip(xk.tolist(), zk.tolist()))
log(f"[KDD99] m={m1}; số src_bytes phân biệt={len(set(xk.tolist()))}; max={xk.max()}; trung vị={int(np.median(xk))}; "
    f"p99={int(np.percentile(xk, 99))}; tỉ lệ tấn công={zk.mean():.3f}; tỉ lệ src_bytes=0: {(xk == 0).mean():.3f}")
R["kdd"] = dict(m=m1, distinct=len(set(xk.tolist())), max=int(xk.max()), attack_rate=float(zk.mean()))
e1 = S.ExactOnePass()
for x, y in pts1:
    e1.update(x, y)
best1 = e1.best()
scan1 = dict(e1.scan())
log(f"[KDD99] m={m1}, N=2^30, D={len(e1.A)}; chính xác 1 lượt: j={best1[0]}, L={best1[1]:.6f}, bộ nhớ {e1.memory()} ô")


def true_loss(j):
    a = b = c = 0.0
    tA = sum(e1.A.values()); tB = sum(e1.B.values()); tC = sum(e1.C.values())
    for x in e1.A:
        if x <= j:
            a += e1.A[x]; b += e1.B[x]; c += e1.C[x]
    return S.l_mse_from_moments((a, b, c), (tA - a, tB - b, tC - c), m1)


# Tính L thật cho một j bất kỳ bằng tiền tố đã sắp xếp (nhanh)
xs_sorted = sorted(e1.A)
pref = {}
a = b = c = 0.0
tA, tB, tC = sum(e1.A.values()), sum(e1.B.values()), sum(e1.C.values())
for x in xs_sorted:
    a += e1.A[x]; b += e1.B[x]; c += e1.C[x]
    pref[x] = (a, b, c)
import bisect


def L_true(j):
    i = bisect.bisect_right(xs_sorted, j) - 1
    a, b, c = pref[xs_sorted[i]] if i >= 0 else (0.0, 0.0, 0.0)
    return S.l_mse_from_moments((a, b, c), (tA - a, tB - b, tC - c), m1)


opt1 = best1[1]
rows_exp = []
configs = [(50, 64, 4), (100, 128, 4), (200, 256, 4), (400, 512, 4), (800, 1024, 4)]
tp_pts, op_pts = [], []
for k, w, dep in configs:
    (jt, _), mem_t, nc_t = S.two_pass(pts1, N1, k, seed=5)
    t1 = time.time()
    (jo, _), mem_o, nc_o = S.one_pass_countmin(pts1, N1, k, w, dep, seed=5)
    gap_t, gap_o = L_true(jt) - opt1, L_true(jo) - opt1
    rows_exp.append([k, nc_t, mem_t, f"{gap_t:.2e}", mem_o, f"{gap_o:.2e}"])
    tp_pts.append((mem_t, max(gap_t, 1e-12))); op_pts.append((mem_o, max(gap_o, 1e-12)))
    log(f"[KDD99] k={k}: 2 lượt mem={mem_t} gap={gap_t:.2e} | 1 lượt CM (w={w}, d={dep}) mem={mem_o} gap={gap_o:.2e} ({time.time()-t1:.1f}s)")
write_table("stream_compare", ["Cỡ mẫu k", "Ứng viên", "Bộ nhớ 2 lượt", "Chênh lỗi 2 lượt", "Bộ nhớ 1 lượt (CM)", "Chênh lỗi 1 lượt"],
            rows_exp, "rrrrrr")
fig, ax = plt.subplots(figsize=(5.4, 2.8))
ks = [r[0] for r in rows_exp]
ax.loglog(ks, [p[0] for p in tp_pts], "o-", color="#003366", label="2 lượt: mẫu rồi đếm chính xác")
ax.loglog(ks, [p[0] for p in op_pts], "s-", color="#ce1628", label="1 lượt: reservoir + Count-Min")
ax.axhline(e1.memory(), color="gray", ls="--"); ax.text(ks[0], e1.memory() * 1.15, f"chính xác 1 lượt: {e1.memory()} ô (D = {len(e1.A)})", fontsize=7, color="gray")
ax.set_xlabel("Cỡ mẫu reservoir k"); ax.set_ylabel("Bộ nhớ (số ô)"); ax.legend(frameon=False, fontsize=7, loc="center right")
fig.savefig(os.path.join(FIG, "gap_memory.pdf")); plt.close(fig)
R["stream"] = dict(m=m1, N=N1, D=len(e1.A), exact_mem=e1.memory(), opt=opt1, rows=rows_exp)

# ====================================================================== 11. MPC
(jm, lm), info = S.mpc_split(pts1, N1, seed=3)
gap_m = L_true(jm) - opt1
log(f"[MPC] {info['machines']} máy x ~{info['per_machine']} điểm; mẫu {info['sample']}, ứng viên {info['candidates']}, "
    f"tin nhắn lớn nhất {info['max_msg']} đoạn, {info['rounds']} vòng; chênh lỗi {gap_m:.2e}")
write_table("mpc_run", ["Đại lượng", "Giá trị"],
            [["Số điểm m", m1], ["Số máy (căn m)", info["machines"]], ["Điểm mỗi máy", info["per_machine"]],
             ["Số mẫu gửi trung tâm", info["sample"]], ["Số ứng viên", info["candidates"]],
             ["Tin nhắn lớn nhất của một máy (số đoạn)", info["max_msg"]], ["Số vòng logic", info["rounds"]],
             ["L(ĵ) − OPT", f"{gap_m:.2e}"]], "lr")
R["mpc"] = dict(info, gap=gap_m)
# bảng đánh đổi beta
rows_b = []
for beta in (1 / 2, 1 / 3, 1 / 4):
    rows_b.append([f"1/{round(1/beta)}", int(round(m1 ** (1 - beta))), int(round(m1 ** beta)), math.ceil(1 / beta),
                   math.ceil(1 / beta)])
write_table("beta_tradeoff", ["$\\beta$", "Số máy $m^{1-\\beta}$", "Bộ nhớ mỗi máy $m^{\\beta}$", "Số vòng $O(1/\\beta)$", "Số lượt streaming $O(1/\\beta)$"],
            rows_b, "lrrrr")

# ====================================================================== 12. Phân loại: breast cancer (mis và Gini), Gini = 2 MSE
b = bc.frame
xr = ((b["mean radius"] - b["mean radius"].min()) / (b["mean radius"].max() - b["mean radius"].min()) * 99).round().astype(int)
yb = np.where(b.target == 1, 1, -1)                      # +1 lành tính, -1 ác tính
ptsb = list(zip(xr.tolist(), yb.tolist()))
js = sorted(set(xr))
mis = [(j, S.brute_force_loss(ptsb, j, "mis")) for j in js]
gin = [(j, S.brute_force_loss(ptsb, j, "gini")) for j in js]
jm_, lm_ = min(mis, key=lambda t: t[1]); jg_, lg_ = min(gin, key=lambda t: t[1])
worst = S.gini_equals_two_mse(ptsb)
log(f"[Phân loại/breast_cancer] m={len(ptsb)}; sai số phân loại tốt nhất j={jm_}, L={lm_:.4f}; Gini tốt nhất j={jg_}, L={lg_:.4f}; "
    f"max|L_Gini - 2 L_MSE| = {worst:.2e}")
write_table("cancer_split", ["Tiêu chí", "Ngưỡng j tốt nhất", "L(j)"],
            [["Tỉ lệ phân loại sai", jm_, f"{lm_:.4f}"], ["Gini impurity", jg_, f"{lg_:.4f}"]], "lrr")
fig, ax = plt.subplots(1, 3, figsize=(6.3, 2.5))
ax[0].scatter(xs0, ys0, s=4, alpha=.35, color="#003366")
ax[0].axvline(best0[0] + .5, color="#ce1628"); ax[0].set_xlabel("x = BMI rời rạc (N = 64)"); ax[0].set_ylabel("y chuẩn hoá")
ax[0].set_title("Dữ liệu diabetes", fontsize=9)
ax[1].plot([j for j, _ in scan0], [l for _, l in scan0], color="#003366")
ax[1].axvline(best0[0], color="#ce1628"); ax[1].set_xlabel("ngưỡng j"); ax[1].set_ylabel("L_MSE(j)")
ax[1].set_title("Hồi quy: j = %d" % best0[0], fontsize=9)
ax[2].plot([j for j, _ in mis], [l for _, l in mis], color="#ce1628", label="phân loại sai")
ax[2].plot([j for j, _ in gin], [l for _, l in gin], color="#003366", label="Gini")
ax[2].set_xlabel("ngưỡng j"); ax[2].set_ylabel("L(j)"); ax[2].legend(frameon=False, fontsize=7.5); ax[2].set_title("Phân loại: breast cancer", fontsize=9)
fig.tight_layout(pad=.4); fig.savefig(os.path.join(FIG, "split_demo.pdf")); plt.close(fig)
R["cancer"] = dict(m=len(ptsb), mis=(jm_, lm_), gini=(jg_, lg_), identity_gap=worst)

# ====================================================================== 13. Cận dưới: quy dẫn Index
z, i_ = [0, 1, 1, 0], 2
n_, B_, T_ = 4, 4, 1600
lm_, lp_ = S.index_gap(z, i_, B_, T_)
m_idx = len(S.index_instance(z, i_, B_, T_))
log(f"[Index] n=4, z={z}, i={i_}: L(j-)={lm_:.5f}, L(j+)={lp_:.5f}, m={m_idx}; ngưỡng thắng: {'j-' if lm_ < lp_ else 'j+'} (z_i={z[i_-1]})")
rows_i = []
for zz in ([0, 1, 1, 0], [0, 0, 1, 0]):
    a_, b_ = S.index_gap(zz, i_, B_, T_)
    rows_i.append([str(zz), zz[i_ - 1], f"{a_:.5f}", f"{b_:.5f}", "j-" if a_ < b_ else "j+"])
write_table("index_gap", ["Dãy bit z của Alice", "z_i (i = 2)", "L(j-), j- = 3", "L(j+), j+ = 4", "Ngưỡng thắng"], rows_i, "lrrrr")
R["index"] = dict(L_minus=lm_, L_plus=lp_, m=m_idx)

# ====================================================================== ghi kết quả
json.dump(R, open(os.path.join(RES, "summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2, default=str)
open(os.path.join(RES, "run_log.txt"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
log("Xong.")
