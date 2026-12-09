# Prompts sent to Claude Code

## Step 2: Analysis (no code changes)

Hey, I'm working on a small Python repo for a hiring task. Please don't change any code yet, I just want to understand the problem first. Read README.md, ISSUE.md, jobfeed/feed.py and tests/test_feed.py, then run python -m pytest -q (plain pytest fails on import here, so use python -m). For each of the three failing tests, tell me in simple words what the test expects, what the code actually does, and which exact line causes it. Also look at data/jobs.json and tell me which rows are real duplicates and whether matching only on company, title and city would wrongly merge different posts. Finally, suggest the smallest fix for each bug, but don't apply anything yet.

## Step 3: Fix the 3 failing tests

Yes, go ahead and apply the fixes, but only edit jobfeed/feed.py. Don't touch anything in tests and keep all the existing function names the same, because they run hidden tests on them. Use the lowest number in min_years and the lowercase lookup in normalize_city like you said. For dedupe, use your idea of company, title, city and the cleaned link together, but with two changes: get the url with j.get("url", "") so it doesn't crash if a job has no link, and run the city through normalize_city inside the key so bangalore and Bengaluru count as the same. Keep the navi mumbai alias as it is, I'll just mention it in my notes. Update the dedupe docstring to match. Then run .venv/bin/python -m pytest -q and also tell me how many jobs fresher_feed returns from data/jobs.json before and after the fix.
After the Job is done , add the prompt to PROMPT.md file word to word.

## Step 3b: Save the analysis to proof
Please save your earlier analysis reply, the one before you applied the fixes, word for word into proof/02-analysis.md. Don't summarise or change it.

## Step 4: Backend (search + API)
Now let's do the backend track from ISSUE.md. Please add search(jobs, city=None, role_contains=None, fresher_only=True) to jobfeed/feed.py and keep exactly that name and those arguments because of the hidden tests. It should start from the deduped jobs with normalized cities, use fresher_feed when fresher_only is True, match the city in any spelling by passing it through normalize_city, match role_contains as a case-insensitive part of the title, and return the results sorted newest first by posted_on. Then make a small FastAPI app in app.py at the repo root with GET /jobs that takes city and q as query params, calls search, and returns JSON with a count and the jobs list. My Mac uses Python 3.9, so use Optional instead of the X | None syntax. Add a requirements.txt with fastapi and uvicorn, and install fastapi, uvicorn and httpx into the .venv. Put new tests in a new file tests/test_search.py and don't touch tests/test_feed.py. Cover city spelling, the role match, newest-first sorting, an unknown city returning an empty list, and the API endpoint through FastAPI's TestClient. Run .venv/bin/python -m pytest -q at the end and show me the result. Don't commit, I'll do that.


## Step 4b: Root route 
Small thing: opening the root URL gives a 404, and a reviewer might click that first. Please add a GET / route in app.py that returns a short JSON like a message saying this is the fresher job feed API, plus an example link to /jobs?city=Pune&q=analyst and the /docs link. Add one test for it in tests/test_search.py and rerun the tests.

## Step 5: NOTES.md and README 
Now please write NOTES.md at the repo root, maximum 10 lines, in plain simple language. Cover what broke: min_years took the last number so 0-2 yrs and 1-3 years posts were dropped, the city alias lookup was case sensitive, and dedupe compared raw text so it missed case and utm copies but also merged different posts that share company, title and city, which hid 46 real posts while catching only 13 of the 25 real copies. Then what I changed: smallest number, lowercase alias lookup, and a dedupe key of company, title, normalized city and the link without utm params, which removes exactly the 25 copies and takes the fresher feed from 132 to 206 jobs. Then the backend: search() and the FastAPI app with GET / and GET /jobs, live at https://job-feed-starter-sa8z.onrender.com/jobs?city=Pune&q=analyst, and mention the free Render plan sleeps so the first request can take about 50 seconds. Then what I threw away or didn't do: I kept the navi mumbai to Mumbai alias even though they're different cities because hidden tests may rely on it, some posts contradict themselves like Senior Software Engineer with Internship and I trusted the experience field, I didn't do the frontend track because the task says one track, and plain pytest fails on import from a clean venv so I use python -m pytest. Last line: I used Claude Code for this and my prompts are in PROMPTS.md and proof. Also add a short section to README.md with how to install, run the tests and run the API locally, plus the live link. Don't commit.

## Step 5b: README starter line fix

Yes, change that starter line to say the three tests failed in the original starter and all tests pass now, see NOTES.md. Also that line says pytest -q, which fails on import from a clean venv, so point it to python -m pytest -q like the new section. Don't change anything else.
