[↑ Round 1](../README.md) · [Master README](../../README.md)

# code

| File | What it does |
|---|---|
| `enc.py` | Minimal MCP stdio client. Every call goes into a JSONL transcript (`ENC_TRANSCRIPT`). The server is `$ENCABULATOR_PYTHON -IB -m encabulator_mcp`. |
| `systems.py` | Builds the linear systems from the benchmark definitions (Der₀, weight −2 cocycles, QCent/Comm) and splits them by torus weight. |
| `solve.py` | Block solver. Every rank, Smith form and determinant is an Encabulator call. |
| `resolve.py` | Exact rank mod p: my own search finds the witnesses, and the Encabulator certifies them. |
| `t1.py`, `run_h*.py`, `h4_*.py` | One driver per problem; see each problem folder. |

`calls_probes.jsonl` logs the format probes made before the runs.
