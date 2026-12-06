import pytest
from lessons.lesson_2 import summarize_statuses

@pytest.fixture
def sample_results():
    return [
        {"name": "test_login", "status": "passed"},
        {"name": "test_profile", "status": "failed"},
    ]

def test_add_user(sample_results):
    sample_results.append({"name": "test_logout", "status": "skipped"})
    actual = summarize_statuses(sample_results)
    assert actual["skipped"] ==1

def test_summarize_without_skipped(sample_results):
    actual = summarize_statuses(sample_results)
    assert actual["skipped"] ==0