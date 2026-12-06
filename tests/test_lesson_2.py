from lessons.lesson_2 import summarize_statuses
import pytest

@pytest.mark.parametrize(
    "results, expected",
    [([], {"passed": 0, "failed": 0, "skipped": 0, "unknown": 0}),
    (
            [
                {"name": "test_login", "status": "passed"},
                {"name": "test_profile", "status": "pased"},
            ],
            {"passed": 1, "failed": 0, "skipped": 0, "unknown": 1},
    ),([
        {"name": "test_login", "status": "passed"},
        {"name": "test_profile", "status": "failed"},
        {"name": "test_logout", "status": "failed"},
        {"name": "test_settings", "status": "skipped"},
    ],{"passed": 1, "failed": 2, "skipped": 1, "unknown": 0}),
     ], ids=["empty", "unknown_status", "mixed_statuses"],
)
def test_summarize_statuses_parametrized(results, expected):
    assert summarize_statuses(results) == expected