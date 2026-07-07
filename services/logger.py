import csv
import os
from datetime import datetime

CSV_FILE = "data/applications.csv"


def initialize_csv():
    os.makedirs("data", exist_ok=True)

    if (
        not os.path.exists(CSV_FILE)
        or os.path.getsize(CSV_FILE) == 0
    ):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Company",
                "Recruiter",
                "Email",
                "Job Title",
                "Date",
                "Status"
            ])


def already_applied(email, job_title):
    initialize_csv()

    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if (
                row["Email"].strip().lower() == email.strip().lower()
                and
                row["Job Title"].strip().lower() == job_title.strip().lower()
            ):
                return True

    return False


def log_application(company, recruiter, email, job_title, status):
    initialize_csv()

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            company,
            recruiter,
            email,
            job_title,
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            status
        ])

    print("Application logged.")