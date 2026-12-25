from app import app

def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200 and r.data == b"ok\n"

def test_index():
    assert b"Hello" in app.test_client().get("/").data
