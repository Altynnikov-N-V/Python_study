results = [
    {"name": "test_ios_login", "status": "failed" },
    {"name": "test_android_login", "status": "passed" }
]

def get_failed_test_names(results):
    failed_names = []
    for result in results:
        if result["status"] == "failed":
            failed_names.append(result["name"])
    return failed_names


def test_get_failed_test_names():
    assert get_failed_test_names(results) == ["test_ios_login"]

def test_names_clear():
    assert get_failed_test_names([]) == []

def test_names_add():
    results1 = [
        {"name": "test_ios_login", "status": "passed"},
        {"name": "test_android_login", "status": "skipped"}
    ]
    assert get_failed_test_names(results1) == []

def test_names_platform():
    platform = [
        {"name": "iOS login", "status": "failed"},
        {"name": "iOS profile", "status": "passed"},
        {"name": "Android login", "status": "failed"}
    ]
    assert get_failed_test_names(platform) == ['iOS login', 'Android login']
