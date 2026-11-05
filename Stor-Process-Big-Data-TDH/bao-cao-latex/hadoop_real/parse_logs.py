# -*- coding: utf-8 -*-
"""Đọc log của các job WordCount chạy thật trên Hadoop 3.3.6 (logs/*.log), tổng hợp ba lần chạy mỗi cấu hình,
ghi results.json và bảng LaTeX ../generated/hadoop_real.tex."""
import json, os, re, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = {"map_in": r"Map input records=(\d+)", "map_out": r"Map output records=(\d+)", "map_bytes": r"Map output bytes=(\d+)",
        "materialized": r"Map output materialized bytes=(\d+)", "comb_in": r"Combine input records=(\d+)", "comb_out": r"Combine output records=(\d+)",
        "red_in": r"Reduce input records=(\d+)", "shuffle": r"Reduce shuffle bytes=(\d+)", "red_out": r"Reduce output records=(\d+)",
        "maps": r"Launched map tasks=(\d+)", "reds": r"Launched reduce tasks=(\d+)", "ms": r"ELAPSED_MS (\d+)"}
runs = {}
for f in sorted(os.listdir(os.path.join(HERE, "logs"))):
    m = re.match(r"(in\d+)_comb-(true|false)_run(\d)\.log", f)
    if not m: continue
    t = open(os.path.join(HERE, "logs", f), encoding="utf-8", errors="replace").read()
    r = {k: int(re.findall(p, t)[-1]) for k, p in KEYS.items() if re.findall(p, t)}
    if "ms" not in r or "red_out" not in r: print("bỏ qua (chưa xong):", f); continue
    runs.setdefault((m.group(1), m.group(2) == "true"), []).append(r)
def fmt(x): return f"{x:,.0f}".replace(",", "\\,")
out, rows = {}, []
for (inp, comb), rs in sorted(runs.items(), key=lambda kv: (-int(kv[0][0][2:]), not kv[0][1])):
    med = {k: st.median(r[k] for r in rs) for k in rs[0]}
    out[f"{inp}_{'combiner' if comb else 'khong'}"] = dict(med, runs=len(rs), ms_all=[r["ms"] for r in rs])
    rows.append((inp, comb, med, rs))
lines = [r"\begin{tabular}{@{}lrrrrr@{}}", r"\toprule",
         r"\textbf{Cấu hình} & \textbf{Map ra} & \textbf{Reduce nhận} & \textbf{Tỉ lệ} & \textbf{Shuffle (MB)} & \textbf{Thời gian (s)} \\", r"\midrule"]
for inp, comb, med, rs in rows:
    ratio = 100 * med["red_in"] / med["map_out"]
    ts = [r["ms"] / 1000 for r in rs]
    lines.append(f"{int(inp[2:])} mapper, {'có' if comb else 'không'} Combiner & {fmt(med['map_out'])} & {fmt(med['red_in'])} & {ratio:.1f}".replace(".", ",") +
                 f"\\% & {med['shuffle'] / 1e6:.2f}".replace(".", ",") + f" & {min(ts):.0f} đến {max(ts):.0f} \\\\")
lines += [r"\bottomrule", r"\end{tabular}"]
open(os.path.join(HERE, "..", "generated", "hadoop_real.tex"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
json.dump(out, open(os.path.join(HERE, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: {x: v[x] for x in ("maps", "map_out", "comb_out", "red_in", "shuffle", "materialized", "ms_all")} for k, v in out.items()}, ensure_ascii=False, indent=1))
