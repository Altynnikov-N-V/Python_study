import pytest


@pytest.fixture
def platforms():
    return ["ios", "android"]


def test_add_platform(platforms):
    platforms.append("web")
    assert len(platforms) == 3


def test_initial_platforms(platforms):
    assert platforms == ["ios", "android"]