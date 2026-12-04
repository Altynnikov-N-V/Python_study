from itertools import count
from unittest import result

status: str = "failed"

if status == "failed":
    print("Тест упал")
elif status == "skipped":
    print("Тест пропущен")
elif status == "passed":
    print("Тест пройден")
else:
    print("Неизвестный статус")


statuses = ["failed", "failed", "skipped", "passed", "pased"]
count = 0
for status in statuses:
    if status == "failed":
        count += 1
        print("Тест упал")
    elif status == "skipped":
        print("Тест пропущен")
    elif status == "passed":
        print("Тест пройден")
    else:
        print("Неизвестный статус")
print(count)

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
assert get_failed_test_names(results) == ["test_ios_login"]
assert get_failed_test_names([]) == []




