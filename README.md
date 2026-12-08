# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && python -m pytest -q` (plain `pytest -q` fails on import from a clean venv). Three tests failed in the original starter; all tests pass now, see `NOTES.md`. The task is in `ISSUE.md`.

## Install, test and run

Needs Python 3.9 or newer.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pytest httpx
.venv/bin/python -m pytest -q          # plain `pytest` fails on import, use `python -m`
.venv/bin/python -m uvicorn app:app --reload
```

Then open http://127.0.0.1:8000/jobs?city=Pune&q=analyst (API docs at http://127.0.0.1:8000/docs).

**Live:** https://job-feed-starter-sa8z.onrender.com/jobs?city=Pune&q=analyst
(free Render plan: it sleeps when idle, so the first request can take about 50 seconds).
