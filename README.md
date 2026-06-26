# dynamo/log-report (fixed Harbor / Terminal-Bench 2 task)

A repaired Harbor (Terminal-Bench 2) task. The underlying task is simple: parse an
Apache-style access log into a small JSON report at `/app/report.json` with
`total_requests`, `unique_ips`, and `top_path`. The original authoring was broken in
several ways; this repo contains the corrected, reproducible, honestly-graded version.

## Layout

```
log-report-solution/        # the fixed task (this is where the corrected solution lives)
  task.toml                 # valid TB2 TOML; top-level artifacts array; allow_internet=false
  instruction.md            # clear task + 4 numbered success criteria
  environment/
    Dockerfile              # base pinned by @sha256 digest; bakes pytest; no leaked solution
    access.log              # task input
  solution/
    solve.py                # reference solution (oracle)
    solve.sh                # runs solve.py
  tests/
    test.sh                 # plain pytest -> /logs/verifier/reward.txt + ctrf.json
    test_outputs.py         # 4 value-checking tests, 1 per success criterion
```

## What was broken, and the fix

| Axis | Defect | Fix |
| --- | --- | --- |
| Format | `artifacts` was a string pointing at the wrong file (`/app/out.json`) | top-level array `["/app/report.json"]` matching the real output |
| Environment | unpinned `FROM python:latest`; agent image leaked `solution_hint.py` | pinned `python:3.13-slim-bookworm@sha256:...`; leaked file removed |
| Verifier | only checked the file exists/non-empty; wrote reward to `/app/reward.txt`, no ctrf | checks real values; writes `/logs/verifier/reward.txt` + `--ctrf /logs/verifier/ctrf.json` |
| Instruction | vague, inconsistent with the verifier | explicit output path/keys + 4 numbered criteria mapped 1:1 to the tests |

## Verify

```bash
harbor run -p log-report-solution -a oracle     # reference solution -> reward 1
harbor run -p log-report-solution --agent nop   # no-op agent        -> reward 0
```

Confirmed on Harbor 0.1.45: oracle scores reward 1 (4/4 tests pass), nop scores reward 0,
and a solution with a wrong count is correctly rejected with reward 0.
