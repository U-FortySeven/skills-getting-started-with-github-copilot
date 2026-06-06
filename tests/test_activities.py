def test_get_activities_returns_all(client):
    res = client.get("/activities")
    assert res.status_code == 200
    data = res.json()
    assert "Chess Club" in data


def test_signup_new_participant_success(client):
    activity = "Chess Club"
    email = "newstudent@mergington.edu"

    res = client.post(f"/activities/{activity}/signup?email={email}")
    assert res.status_code == 200
    assert f"Signed up {email}" in res.json().get("message", "")

    # Verify participant added
    activities = client.get("/activities").json()
    assert email in activities[activity]["participants"]


def test_signup_duplicate_participant_returns_400(client):
    activity = "Chess Club"
    email = "michael@mergington.edu"  # already in sample data

    res = client.post(f"/activities/{activity}/signup?email={email}")
    assert res.status_code == 400


def test_signup_nonexistent_activity_returns_404(client):
    res = client.post("/activities/NoSuchActivity/signup?email=test@x.com")
    assert res.status_code == 404


def test_unregister_existing_participant_success(client):
    activity = "Chess Club"
    email = "michael@mergington.edu"

    res = client.delete(f"/activities/{activity}/participants?email={email}")
    assert res.status_code == 200
    assert f"Unregistered {email}" in res.json().get("message", "")

    activities = client.get("/activities").json()
    assert email not in activities[activity]["participants"]


def test_unregister_nonexistent_participant_returns_404(client):
    activity = "Chess Club"
    email = "noone@mergington.edu"

    res = client.delete(f"/activities/{activity}/participants?email={email}")
    assert res.status_code == 404


def test_unregister_from_nonexistent_activity_returns_404(client):
    res = client.delete("/activities/NoSuchActivity/participants?email=test@x.com")
    assert res.status_code == 404


def test_root_redirects_to_static(client):
    res = client.get("/", follow_redirects=False)
    assert res.status_code in (301, 302, 307, 308)
    assert "/static/index.html" in res.headers.get("location", "")
