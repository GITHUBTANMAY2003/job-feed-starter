from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import search


def job(id, title, city, posted_on, experience="Fresher", company="Acme Labs"):
    return {"id": id, "title": title, "company": company, "city": city,
            "experience": experience, "posted_on": posted_on,
            "url": "https://x/" + id}


JOBS = [
    job("1", "Data Analyst", "bangalore", "2026-11-10"),
    job("2", "Backend Engineer", "Bengaluru", "2026-11-20"),
    job("3", "Senior Data Analyst", "PUNE", "2026-11-15"),
    job("4", "Marketing Intern", "Pune", "2026-11-01"),
    job("5", "Data Analyst", "Pune", "2026-11-25", experience="5+ years"),
]


def ids(results):
    return [j["id"] for j in results]


def test_city_matches_any_spelling():
    for spelling in ["bangalore", "Bangalore", "BENGALURU", " bengaluru "]:
        assert sorted(ids(search(JOBS, city=spelling))) == ["1", "2"]
    assert all(j["city"] == "Bengaluru" for j in search(JOBS, city="bangalore"))


def test_role_contains_is_case_insensitive_part_of_title():
    assert sorted(ids(search(JOBS, role_contains="ANALYST"))) == ["1", "3"]
    assert ids(search(JOBS, city="pune", role_contains="analyst")) == ["3"]


def test_fresher_only_can_be_turned_off():
    assert "5" not in ids(search(JOBS))
    assert "5" in ids(search(JOBS, fresher_only=False))


def test_results_are_newest_first():
    assert ids(search(JOBS)) == ["2", "3", "1", "4"]
    assert ids(search(JOBS, fresher_only=False)) == ["5", "2", "3", "1", "4"]


def test_unknown_city_returns_empty_list():
    assert search(JOBS, city="Atlantis") == []


def test_search_drops_duplicates():
    dup = dict(JOBS[0], title="DATA ANALYST", url="https://x/1?utm_source=feed")
    assert ids(search(JOBS + [dup], role_contains="analyst")) == ["3", "1"]


client = TestClient(app)


def test_root_points_to_example_and_docs():
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert "fresher job feed" in body["message"].lower()
    assert body["example"] == "/jobs?city=Pune&q=analyst"
    assert body["docs"] == "/docs"
    assert client.get(body["example"]).status_code == 200
    assert client.get(body["docs"]).status_code == 200


def test_jobs_endpoint_filters_and_sorts():
    r = client.get("/jobs", params={"city": "pune", "q": "analyst"})
    assert r.status_code == 200
    body = r.json()
    assert body["count"] == len(body["jobs"]) > 0
    for j in body["jobs"]:
        assert j["city"] == "Pune"
        assert "analyst" in j["title"].lower()
    dates = [j["posted_on"] for j in body["jobs"]]
    assert dates == sorted(dates, reverse=True)


def test_jobs_endpoint_without_params_returns_whole_fresher_feed():
    body = client.get("/jobs").json()
    assert body["count"] == len(body["jobs"]) == 206


def test_jobs_endpoint_unknown_city_is_empty():
    assert client.get("/jobs", params={"city": "Atlantis"}).json() == {"count": 0, "jobs": []}
