import csv

departments = [
    "Computer Science",
    "Mathematics",
    "Physics"
]

with open("data/large_campus_events.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "event_id",
        "student_id",
        "event_type",
        "department",
        "event_time"
    ])

    for i in range(1, 10001):
        department = departments[(i - 1) % 3]

        writer.writerow([
            i,
            f"S{i:04d}",
            "check-in",
            department,
            "2026-11-10T08:00:00Z"
        ])

print("Generated 10000 campus events successfully.")
