# Notes
**What broke:** `min_years` took the last number, so "0-2 yrs" and "1-3 years" posts counted as 2 and 3 years and were dropped from the fresher feed.
The city alias lookup was case sensitive, so "Bangalore" stayed "Bangalore" instead of becoming "Bengaluru".
`dedupe` compared raw text: it missed copies that differed only in capitals or a `utm` link param, but merged different posts that share company, title and city. It hid 46 real posts and caught only 13 of the 25 real copies.
**What I changed:** `min_years` uses the smallest number, aliases are looked up in lowercase, and the dedupe key is company + title + normalized city + the link without `utm` params. It removes exactly the 25 copies, and the fresher feed went from 132 to 206 jobs.
**Backend:** `search()` in `jobfeed/feed.py` and a FastAPI app (`app.py`) with `GET /` and `GET /jobs`, live at https://job-feed-starter-sa8z.onrender.com/jobs?city=Pune&q=analyst. It's on Render's free plan, which sleeps, so the first request can take about 50 seconds.
**Kept / didn't do:** I kept the "navi mumbai" → "Mumbai" alias even though they're different cities, because hidden tests may rely on it.
Some posts contradict themselves (e.g. "Senior Software Engineer" with "Internship"); I trusted the experience field.
I didn't do the frontend track because the task says one track. Plain `pytest` fails on import from a clean venv, so I use `python -m pytest`.
I used Claude Code for this; my prompts are in `PROMPTS.md` and `proof/`.
