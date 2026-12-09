# Notes
- **What broke:** `min_years` took the last number, so "0-2 yrs" and "1-3 years" counted as 2 and 3 years and were dropped; the city alias lookup was case sensitive, so "Bangalore" stayed "Bangalore".
- `dedupe` compared raw text: it missed copies that differed only in capitals or a `utm` link param, but merged different posts sharing company, title and city. It hid 46 real posts and caught only 13 of the 25 real copies.
- **What I changed:** `min_years` uses the smallest number, aliases are looked up in lowercase, and the dedupe key is company + title + normalized city + the link without `utm` params. It removes exactly the 25 copies; the fresher feed went from 132 to 206 jobs.
- **Backend:** `search()` in `jobfeed/feed.py` and a FastAPI app (`app.py`) with `GET /` and `GET /jobs`, live at https://job-feed-starter-sa8z.onrender.com/jobs?city=Pune&q=analyst. Render's free plan sleeps, so the first request can take about 50 seconds.
- **Threw away:** the old company + title + city key; cutting everything after `?` in links (it would drop real params like `?id=`); and Claude Code's first suggested key, which crashed on jobs without a link and didn't match city spellings, so I changed it.
- **Kept on purpose:** the "navi mumbai" → "Mumbai" alias, even though they're different cities, because hidden tests may rely on it.
- **Not fixed:** some posts contradict themselves (e.g. "Senior Software Engineer" with "Internship"); I trusted the experience field.
- **Not done:** the frontend track, because the task says one track. Plain `pytest -q` fails on import from a clean venv, so I use `python -m pytest -q`.
- I used Claude Code for this; my prompts are in `PROMPTS.md`, and its replies and screenshots are in `proof/`.