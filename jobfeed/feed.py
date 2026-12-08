"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit, parse_qsl, urlencode

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _clean_url(u):
    """Link without tracking params (utm_*), so x/1 and x/1?utm_source=feed match."""
    s = urlsplit(u)
    q = [(k, v) for k, v in parse_qsl(s.query) if not k.lower().startswith("utm_")]
    return (s.netloc.lower(), s.path.rstrip("/"), urlencode(q))

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city + link.

    Company and title ignore case, city goes through normalize_city (so
    "bangalore" and "Bengaluru" match), and the link ignores utm_* tracking
    params. Different posts for the same role and city have different links,
    so they are kept.
    """
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(), j["title"].strip().lower(),
             normalize_city(j["city"]), _clean_url(j.get("url", "")))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Deduped jobs with normalized cities, filtered and sorted newest first.

    city matches in any spelling ("bangalore", "Bengaluru", "PUNE"), and
    role_contains is a case-insensitive part of the title. Empty or missing
    filters are ignored.
    """
    if fresher_only:
        out = fresher_feed(jobs)
    else:
        out = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains and role_contains.strip():
        part = role_contains.strip().lower()
        out = [j for j in out if part in j["title"].lower()]
    return sorted(out, key=lambda j: j.get("posted_on", ""), reverse=True)
