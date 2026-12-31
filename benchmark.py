"""Compare deterministic page pressure under three retrieval budgets."""
import json
from simulate import CONFIG, simulate


def compare():
    cfg = json.loads(CONFIG.read_text())
    for pages in (0, 1, 2):
        cfg["retrieval"]["max_inject_pages"] = pages
        writes = list(simulate(cfg))[2:]
        victims = [s.split("evict=")[1] for s in writes if not s.endswith("evict=-")]
        free = int(writes[-1].split("free=")[1].split()[0])
        yield pages, len(writes), free, ",".join(victims) or "-"


if __name__ == "__main__":
    print("inject_pages,writes,free_pages,evicted")
    for row in compare():
        print(*row, sep=",")
