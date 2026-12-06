results = [
    {"name": "test_login", "status": "passed"},
    {"name": "test_profile", "status": "failed"},
    {"name": "test_logout", "status": "pased"},
]

def summarize_statuses(results):
    counts = {"passed": 0, "failed": 0, "skipped": 0, "unknown": 0}
    for result in results:
        status =result["status"]
        if status in counts:
            counts[status] +=1
        else:
            counts["unknown"] +=1
    return counts

print(summarize_statuses(results))
