# -*- coding: utf-8 -*-
"""Mô phỏng các thành phần của hệ sinh thái Hadoop bằng Python thuần (không cần cụm máy).

Mỗi hàm tương ứng một cơ chế đã trình bày ở Chương 2: HDFS (chia block, đặt bản sao, node hỏng),
MapReduce (WordCount có Combiner, group-by-sum), YARN (max-min fairness), Sqoop (chia theo khoảng khoá),
HBase (row key, hotspot, salting), Kafka (offset và lag), ZooKeeper (bầu leader bằng znode tuần tự),
Oozie (DAG workflow). Đây là mô phỏng thuật toán, không phải hệ thống thật.
"""
import math, re
from collections import defaultdict, Counter


# ---------------------------------------------------------------- HDFS
def hdfs_split_blocks(file_mb, block_mb=128):
    blocks, left = [], file_mb
    while left > 0:
        sz = min(block_mb, left)
        blocks.append(sz)
        left -= sz
    return blocks


def hdfs_place_blocks(blocks, num_nodes, replication=3):
    """Mỗi block đặt trên `replication` DataNode khác nhau, xoay vòng (không có rack awareness)."""
    if replication > num_nodes:
        raise ValueError("replication phải <= số DataNode")
    placement = [[(b + r) % num_nodes for r in range(replication)] for b in range(len(blocks))]
    load = [0] * num_nodes
    for nodes in placement:
        for n in nodes:
            load[n] += 1
    return placement, load


def hdfs_node_failure(placement, num_nodes, failed):
    """NameNode phát hiện DataNode `failed` mất heartbeat, tái nhân bản sang node ít tải nhất
    (và chưa giữ bản của block đó)."""
    load = [0] * num_nodes
    for nodes in placement:
        for n in nodes:
            if n != failed:
                load[n] += 1
    new, events = [], []
    for b, nodes in enumerate(placement):
        if failed not in nodes:
            new.append(list(nodes))
            continue
        nodes = [n for n in nodes if n != failed]
        cands = [n for n in range(num_nodes) if n != failed and n not in nodes]
        if not cands:                      # số node còn sống < hệ số nhân bản: không thể phục hồi đủ bản
            new.append(nodes)
            events.append((b, failed, None))
            continue
        best = min(cands, key=lambda c: (load[c], c))
        nodes.append(best)
        load[best] += 1
        new.append(nodes)
        events.append((b, failed, best))
    return new, events


# ---------------------------------------------------------------- MapReduce
def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def mapreduce_wordcount(text, num_mappers=4, num_reducers=3, combiner=True):
    """Map -> (Combiner) -> Shuffle & Sort -> Reduce. Trả về kết quả và số cặp phải truyền qua mạng."""
    words = tokenize(text)
    size = math.ceil(len(words) / num_mappers)
    splits = [words[i:i + size] for i in range(0, len(words), size)]
    map_out = []
    for sp in splits:
        pairs = [(w, 1) for w in sp]                       # hàm map
        if combiner:                                        # Combiner = reducer chạy cục bộ trên máy map
            c = Counter()
            for w, v in pairs:
                c[w] += v
            pairs = list(c.items())
        map_out.append(pairs)
    shuffled = [defaultdict(list) for _ in range(num_reducers)]
    for pairs in map_out:                                   # shuffle: hash(key) mod R
        for w, v in pairs:
            shuffled[hash_key(w) % num_reducers][w].append(v)
    result = {}
    for r in range(num_reducers):                           # sort theo khoá rồi reduce
        for w in sorted(shuffled[r]):
            result[w] = sum(shuffled[r][w])
    sent = sum(len(p) for p in map_out)
    return result, sent, len(words), [sum(len(v) for v in s.values()) for s in shuffled]


def hash_key(s):
    """Hash ổn định (hash() của Python đổi theo mỗi lần chạy)."""
    h = 5381
    for ch in s:
        h = (h * 33 + ord(ch)) & 0xFFFFFFFF
    return h


def mapreduce_groupby_sum(rows, key, val):
    """Câu 7 và Câu 10: map xuất (key, value), reduce cộng."""
    acc = defaultdict(float)
    for r in rows:
        acc[r[key]] += r[val]
    return dict(sorted(acc.items()))


# ---------------------------------------------------------------- YARN: max-min fairness
def progressive_filling(total, demands):
    """Cấp phát max-min công bằng (progressive filling): nâng đều mức cấp cho các ứng dụng chưa đủ,
    ứng dụng đủ yêu cầu thì dừng nhận. Đây là chính sách của Fair Scheduler với một loại tài nguyên."""
    n = len(demands)
    alloc = [0.0] * n
    remaining = float(total)
    active = sorted(range(n), key=lambda i: demands[i])
    prev = 0.0
    k = 0
    while k < n and remaining > 1e-12:
        i = active[k]
        left = n - k
        step = min(demands[i] - prev, remaining / left)
        for j in active[k:]:
            alloc[j] += step
        remaining -= step * left
        prev += step
        if step < demands[i] - (prev - step) - 1e-12:      # hết tài nguyên giữa chừng
            break
        k += 1
    return alloc


# ---------------------------------------------------------------- Sqoop: chia theo khoảng khoá
def sqoop_split_range(keys, num_mappers):
    """Sqoop thật: lấy MIN, MAX của cột chia rồi chia đều KHOẢNG GIÁ TRỊ cho các mapper."""
    lo, hi = min(keys), max(keys)
    width = (hi - lo + 1) / num_mappers
    bounds = [(lo + i * width, lo + (i + 1) * width) for i in range(num_mappers)]
    counts = [0] * num_mappers
    for k in keys:
        counts[min(int((k - lo) // width), num_mappers - 1)] += 1
    return bounds, counts


def sqoop_split_rows(keys, num_mappers):
    """Chia đều SỐ DÒNG (để so sánh: lý tưởng nhưng không phải cách Sqoop làm mặc định)."""
    n = len(keys)
    size = math.ceil(n / num_mappers)
    return [len(keys[i:i + size]) for i in range(0, n, size)]


# ---------------------------------------------------------------- HBase: row key và hotspotting
def hbase_region_counts(row_keys, num_regions, split_points):
    """Region theo khoảng khoá đã sắp xếp theo từ điển. Trả về số hàng mỗi region."""
    counts = [0] * num_regions
    for k in row_keys:
        r = sum(1 for sp in split_points if k >= sp)
        counts[r] += 1
    return counts


def salted_key(user_id, ts, buckets=4):
    salt = sum(ord(c) for c in user_id) % buckets
    return f"{salt}_{ts}_{user_id}"


def hbase_scan(store, start, stop):
    """Scan [start, stop): HBase loại trừ stop row."""
    return [k for k in sorted(store) if start <= k < stop]


# ---------------------------------------------------------------- Kafka: offset và lag
def kafka_trace(partitions, produced, consumed, batches):
    log_end = [0] * partitions
    committed = [0] * partitions
    rows = []
    for t in range(1, batches + 1):
        for p in range(partitions):
            log_end[p] += produced
        for p in range(partitions):
            committed[p] = min(log_end[p], committed[p] + consumed)
        rows.append((t, list(log_end), list(committed), [le - c for le, c in zip(log_end, committed)]))
    return rows


# ---------------------------------------------------------------- ZooKeeper: bầu leader bằng znode tuần tự
def zk_elect(znodes):
    """znodes: {tên: số thứ tự znode tuần tự}. Số nhỏ nhất đang tồn tại là leader."""
    return min(znodes, key=znodes.get) if znodes else None


def zk_failover(znodes, dead):
    alive = {k: v for k, v in znodes.items() if k != dead}
    return alive, zk_elect(alive)


# ---------------------------------------------------------------- Oozie: DAG workflow
def oozie_run(dag, fail_at=None):
    """dag: [(tên, [phụ thuộc])] theo thứ tự topo. Nút có phụ thuộc chưa OK thì bị SKIPPED."""
    status, log = {}, []
    for name, deps in dag:
        if not all(status.get(d) == "OK" for d in deps):
            status[name] = "SKIPPED"
        elif name == fail_at:
            status[name] = "FAILED"
        else:
            status[name] = "OK"
        log.append((name, status[name]))
    return log
