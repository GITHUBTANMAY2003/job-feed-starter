I didn't change any code. One note on running the tests: `python` doesn't exist on this machine, and the system `python3` doesn't have pytest installed. The repo's `.venv` does, so I ran `.venv/bin/python -m pytest -q`. Result: **3 failed**, the same output as `proof/01-tests-before-fix.txt`.

## The three failing tests

**1. `test_city_aliases_ignore_case`**
- **What it expects:** city names are recognised whatever their capitals. `"bangalore"` and `"Bangalore"` should both become `"Bengaluru"`, and `"PUNE"` should become `"Pune"`.
- **What the code does:** it looks the name up in the alias list exactly as written. The list only has lowercase keys, so `"Bangalore"` isn't found. The code then just tidies the capitals and returns `"Bangalore"`. (`"PUNE"` already works because the tidy-up turns it into `"Pune"`.)
- **Line:** [feed.py:12](jobfeed/feed.py:12): `return CITY_ALIASES.get(c, c.title())`
- **Smallest fix:** `return CITY_ALIASES.get(c.lower(), c.title())`

**2. `test_min_years_takes_the_lowest_number`**
- **What it expects:** for a range, the smallest number. `"0-2 yrs"` gives 0, `"1-3 years"` gives 1, `"5+ years"` gives 5.
- **What the code does:** it finds every number but returns the **last** one. So `"0-2 yrs"` gives 2 and `"1-3 years"` gives 3, and those posts get thrown out as not-for-freshers. That's 64 rows in the data (32 of each), which is the "freshers are missing" bug in ISSUE.md.
- **Line:** [feed.py:20](jobfeed/feed.py:20): `return int(nums[-1]) if nums else None`
- **Smallest fix:** `return min(int(n) for n in nums) if nums else None`. `int(nums[0])` would also pass, but `min` still works if a range is ever written backwards.

**3. `test_dedupe_ignores_case_and_tracking_params`**
- **What it expects:** two copies of the same post count as one even when one is in different capitals (`DATA ANALYST`, `pune`) and has `?utm_source=feed` on the link.
- **What the code does:** it builds the duplicate key from the raw text, so `"Data Analyst"` and `"DATA ANALYST"` look different. It keeps both.
- **Line:** [feed.py:31](jobfeed/feed.py:31): `k = (j["company"], j["title"], j["city"])`

## Duplicates in `data/jobs.json`

There are **25 real duplicates**: 25 pairs where the second row is a copy of the first with `?utm_source=feed` added to the link. All of them are rows J301–J325, each copying an earlier row (J307 copies J006, J324 copies J011, and so on). Within every pair, the company, title (ignoring capitals), city, experience and date are identical.

**Matching only on company, title and city does merge different posts.** Many companies list the same role in the same city more than once, with different links, experience levels and dates. For example:
- J021 (0-1 years) and J173 (5+ years): Saffron Media, Backend Engineer, Gurgaon
- J025, J076 and J161: Kite Finance, Graphic Designer Intern, Pune, with Internship, 2+ years and 5+ years

Here is how many rows each version of the key would drop:

| Key | Rows dropped | Real duplicates caught | Different posts merged by mistake |
|---|---|---|---|
| Current (case-sensitive) | 59 | 13 of 25 | 46 |
| Lowercased company + title + city | 76 | 25 of 25 | **51** |
| Same, plus city aliases | 94 | 25 of 25 | **69** |

The current key is already harmful. It hides 46 real posts, some of them fresher posts, while missing half the real copies.

## Suggested fix for dedupe

Key on the lowercased company, title and city **plus the link with tracking parameters removed**. With the link in the key, two rows are merged only if they really are the same post:

```python
from urllib.parse import urlsplit, parse_qsl, urlencode

def _clean_url(u):
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query) if not k.lower().startswith("utm_")]
    return (s.netloc.lower(), s.path.rstrip("/"), urlencode(q))

k = (j["company"].strip().lower(), j["title"].strip().lower(),
     j["city"].strip().lower(), _clean_url(j["url"]))
```

On this data, that catches all 25 real duplicates and merges nothing else, and it passes the test. ISSUE.md mentions hidden tests, so it's safer to keep the company, title and city in the key alongside the link than to key on the link alone. The docstring on [feed.py:28](jobfeed/feed.py:28) would need updating to match.

Separately, the alias list maps `"navi mumbai"` to `"Mumbai"`, but those are different cities. It doesn't break any test, but it's worth a line in NOTES.md.

My scripts for checking the data are `/private/tmp/claude-501/s/134391245190/scratchpad/dups.py` and `/private/tmp/claude-501/s/134391245190/scratchpad/count.py` (outside the repo).

Should I apply these three fixes and re-run the tests?
