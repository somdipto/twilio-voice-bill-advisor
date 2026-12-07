from engine import parse_kwh, bill
from server import answer

def test_parse():
    assert parse_kwh("about 1,250 units") == 1250.0
    assert parse_kwh("no idea") is None

def test_bill_matches_engine():
    assert bill(200)["total"] == 909.0

def test_answer_mentions_sample_data():
    assert "sample tariffs" in answer("200", {})

def test_reprompt():
    assert "did not catch" in answer("hello", {})
