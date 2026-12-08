"""Small HTTP API for the fresher job feed.

Run: .venv/bin/python -m uvicorn app:app --reload
Try: http://127.0.0.1:8000/jobs?city=Pune&q=analyst
"""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from jobfeed.feed import load, search

DATA = Path(__file__).resolve().parent / "data" / "jobs.json"
JOBS = load(str(DATA))

app = FastAPI(title="Fresher job feed")


@app.get("/")
def root():
    return {
        "message": "This is the fresher job feed API.",
        "example": "/jobs?city=Pune&q=analyst",
        "docs": "/docs",
    }


@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None):
    results = search(JOBS, city=city, role_contains=q)
    return {"count": len(results), "jobs": results}
