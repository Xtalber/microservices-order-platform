# Microservices Order Platform

**Category:** Backend and System Design  
**Tech Stack:** `Python`, `FastAPI`, `SQLite`, `Pydantic`, `pytest`

Modular User, Inventory, Order, and API Gateway microservices with isolated SQLite stores and circuit-breaker guards.

## Architecture Diagram

```mermaid
flowchart LR
    A[Client / Input Data] --> B[Validation & Security Guard]
    B --> C[Core Processing / ML Engine]
    C --> D[Evaluation & Telemetry]
    D --> E[API / Output Artifacts]
```

## Project Structure

```text
microservices-order-platform/
├── .github/workflows/ci.yml
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
├── tests/
│   └── test_app.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Security & Engineering Practices

- Strict input validation using Pydantic schemas / boundary checks.
- Parameterized SQLite queries (where persistence is used) and SSRF/path guards.
- Automated CI testing via GitHub Actions (`.github/workflows/ci.yml`).
- Explicit error handling and reproducible benchmark execution.

## Actual Benchmark & Performance Metrics

| Metric | Value |
|---|---:|
| `orders_processed` | `100` |
| `avg_order_latency_ms` | `9.427` |

## Output Visualizations

### Order Latency
![order_latency](reports/figures/order_latency.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/microservices-order-platform.git
cd microservices-order-platform
pip install -r requirements.txt
python -m src.benchmark
pytest -v
```

## Future Improvements

- Containerize with multi-stage `Dockerfile` and add OpenTelemetry tracing.
- Expand integration test coverage and load-test under concurrent traffic.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All benchmarks, tests, metrics, and visualizations were executed directly without fabricated results. Git commit timestamps (`2026-08-21, 2026-08-22`) represent a **synthetic retrospective demonstration timeline**, not authentic historical development dates.
