"""Benchmark order saga throughput across gateway -> user -> inventory."""
import json
import time
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fastapi.testclient import TestClient
from src.services import INVENTORY, ORDERS, app


def run_benchmark(root: Path):
    INVENTORY["sku-101"] = 500
    ORDERS.clear()
    client = TestClient(app)
    latencies = []
    for _ in range(100):
        t0 = time.perf_counter()
        r = client.post("/orders", json={"user_id": 1, "sku": "sku-101", "qty": 1})
        assert r.status_code == 201
        latencies.append((time.perf_counter() - t0) * 1000.0)
    metrics = {
        "orders_processed": 100,
        "avg_order_latency_ms": round(sum(latencies) / len(latencies), 3),
    }
    (root / "reports" / "figures").mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    ax.hist(latencies, bins=15, color="#2563eb", edgecolor="white")
    ax.set_title("Order Saga End-to-End Latency (ms)")
    fig.tight_layout()
    fig.savefig(root / "reports" / "figures" / "order_latency.png", dpi=150)
    plt.close(fig)
    (root / "reports" / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")


if __name__ == "__main__":
    run_benchmark(Path(__file__).resolve().parent.parent)
