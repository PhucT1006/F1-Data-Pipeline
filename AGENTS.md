# AGENTS.md — F1 Data Pipeline

## Project Summary

Parameterized Formula 1 data engineering pipeline using Python (`tif1`, `pandas`, `boto3`), AWS Medallion Architecture (S3 Bronze, PySpark/Delta Lake Silver, Glue/Athena Gold), and a local DuckDB mode.

## Core Architecture & Stack Rules

- **Data Source:** Always use `tif1` for F1 telemetry and session data. Do **not** introduce or revert to `fastf1`.
- **CLI:** Use Python's built-in `argparse` for parameterized runs (year, round/circuit, session type, local vs. AWS mode). Always validate types (e.g., `year` must be an `int`, not a `str`).
- **Scope:** Keep this strictly a data engineering and ML repo. Do not add web frameworks (React, FastAPI) or unnecessary orchestration overhead unless explicitly requested.
- **Engineering Principles:**
  - Keep extraction stateless and idempotent (re-running a race weekend must not create duplicate rows or corrupted files).
  - Stage extracted CSVs (laps, weather, results) in `data/cache/` and clean up local staging files after successful upload.
  - Handle both standard weekends (FP1/FP2/FP3/Q/R) and sprint weekends gracefully.
  - Keep Athena queries partition-pruned and cost-conscious.

## Repository Layout

- `src/extraction.py` — Currently the main script for `tif1` data access and extraction (planned modules like AWS utilities and processing will be added in later phases).
- `data/cache/` — Temporary local staging directory for exported CSVs (never commit CSVs).
- `docs/codex_handoff.md` — Current project status and roadmap (local only, gitignored).

## Environment & Commands

- Activate virtual environment (Windows PowerShell): `.venv\Scripts\Activate.ps1`
- Install dependencies: `pip install -r requirements.txt`
- Run tests (when added): `pytest`

## Security & Human-in-the-Loop Guardrails

- **Secrets:** Never hardcode AWS keys, bucket names, or credentials. Always load them from `.env` via `python-dotenv`, and never print or log secret values.
- **Plan First:** Before making ANY file changes, including single-file
  edits, additions, deletions, or refactoring, follow these steps:
  1. Explain what you are proposing to change.
  2. Explain why the change is needed.
  3. Show the proposed code and where it belongs.
  4. Show the expected result with examples where applicable.
  5. Wait for my explicit approval before making any changes.
  Read-only inspection does not require approval.
- **AWS & Terminal Commands:** Never execute live AWS write/delete commands (`boto3` uploads, S3 deletes, Glue/Athena jobs) without asking for explicit confirmation first.
- **Learning Mode:** Treat this project as a learning experience.
  Explain new concepts, syntax, engineering patterns, and design
  decisions. Include practical examples and explain how they relate
  to real-world data engineering practices. Prefer incremental,
  understandable changes over large implementations.

## Session Handoff

When asked to update `docs/codex_handoff.md`, overwrite it with:

1. **Completed:** What was finished and committed.
2. **Current State:** Key files changed and any known issues/blockers.
3. **Next Steps:** The exact 1–3 tasks to tackle next.
