# Prompts sent to Claude Code

## Step 2: Analysis

Hey, I'm working on a small Python repo for a hiring task. Please don't change any code yet, I just want to understand the problem first. Read README.md, ISSUE.md, jobfeed/feed.py and tests/test_feed.py, then run python -m pytest -q (plain pytest fails on import here, so use python -m). For each of the three failing tests, tell me in simple words what the test expects, what the code actually does, and which exact line causes it. Also look at data/jobs.json and tell me which rows are real duplicates and whether matching only on company, title and city would wrongly merge different posts. Finally, suggest the smallest fix for each bug, but don't apply anything yet.

## Step 3: Fix

Yes, go ahead and apply the fixes, but only edit jobfeed/feed.py. Don't touch anything in tests and keep all the existing function names the same, because they run hidden tests on them. Use the lowest number in min_years and the lowercase lookup in normalize_city like you said. For dedupe, use your idea of company, title, city and the cleaned link together, but with two changes: get the url with j.get("url", "") so it doesn't crash if a job has no link, and run the city through normalize_city inside the key so bangalore and Bengaluru count as the same. Keep the navi mumbai alias as it is, I'll just mention it in my notes. Update the dedupe docstring to match. Then run .venv/bin/python -m pytest -q and also tell me how many jobs fresher_feed returns from data/jobs.json before and after the fix.
After the Job is done , add the prompt to PROMPT.md file word to word.

## Small Fix
Please save your earlier analysis reply, the one before you applied the fixes, word for word into proof/02-analysis.md. Don't summarise or change it.