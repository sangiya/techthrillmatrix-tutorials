"""Estimate a service's daily workload."""

def daily_page_requests(students, pages_per_student):
    return students * pages_per_student


if __name__ == "__main__":
    print(daily_page_requests(100, 5))
