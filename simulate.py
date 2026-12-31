"""Deterministic paged KV and SFT budget simulation."""
import json
from collections import deque
from pathlib import Path

CONFIG = Path(__file__).parent / "configs/s0.json"


def simulate(cfg):
    d, k, r, t = (cfg[key] for key in ("decoder", "kv_cache", "retrieval", "training"))
    if k["dtype"] != "fp16" or r["dtype"] != "fp16" or k["eviction"] != "fifo":
        raise ValueError("S0 supports FP16 and FIFO only")
    if d["query_heads"] % d["kv_heads"]:
        raise ValueError("invalid GQA groups")
    stride = 2 * d["layers"] * d["kv_heads"] * d["head_dim"] * 2
    slots, remainder = divmod(k["page_bytes"], stride)
    pages = k["pool_pages"] - k["pinned_pages"]
    if remainder or pages <= 0 or k["pinned_pages"] * slots != t["prefix"]:
        raise ValueError("invalid page layout")
    length = t["prefix"] + t["input"] + t["target"]
    steps, tail = divmod(t["samples"], t["micro_batch"] * t["accumulate"])
    if tail or length > slots * k["pool_pages"]:
        raise ValueError("invalid training batch")
    pool = k["page_bytes"] * k["pool_pages"]
    scratch = r["top_k"] * r["vector_dim"] * 2
    yield f"context={slots * k['pool_pages']} kv_bytes={pool} resident_bytes={pool + scratch + 64}"
    yield f"tokens={length * t['samples']} supervised={t['target'] * t['samples']} updates={steps}"
    queue = deque(maxlen=pages)
    for phase, count in (("input", 3), ("inject", r["max_inject_pages"]), ("decode", 2)):
        for i in range(count):
            victim = queue[0] if len(queue) == pages else "-"
            queue.append(f"{phase}.{i}")
            yield f"write={queue[-1]} free={pages - len(queue)} evict={victim}"


if __name__ == "__main__":
    for line in simulate(json.loads(CONFIG.read_text())):
        print(line)
