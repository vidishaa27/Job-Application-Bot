from services.linkedin import LinkedInService
from services.keyword_engine import matches
from services.logger import already_applied, log_application
from services.statistics import Statistics
from services.validator import validate_resume
from services.gmail_api import send_email

from config import RESUME_PATH, SENDER_NAME


def main():

    linkedin = LinkedInService()

    jobs = linkedin.fetch_jobs()

    stats = Statistics()

    validate_resume(RESUME_PATH)

    for job in jobs:

        print("\n-----------------------------------")
        print(f"Checking: {job.title}")
        print("-----------------------------------")

        job_text = f"{job.title}\n{job.description}"

        # Keyword Filtering
        if not matches(job_text):

            print("❌ Not relevant")

            continue

        print("✅ Relevant Job")

        # Duplicate Detection
        if already_applied(job.recruiter_email):

            print("⚠ Already Applied")

            stats.duplicate_found()

            continue

        try:

            subject = f"Application for {job.title}"

            body = f"""
Dear {job.recruiter},

I hope you're doing well.

I came across the {job.title} opportunity at {job.company}.

Please find my resume attached.

Regards,

{SENDER_NAME}
"""

            send_email(
                receiver=job.recruiter_email,
                subject=subject,
                body=body,
                attachment_path=RESUME_PATH
            )

            log_application(
                company=job.company,
                recruiter=job.recruiter,
                email=job.recruiter_email,
                job_title=job.title,
                status="Sent"
            )

            stats.email_sent(job.company)

            print("✅ Application Sent")

        except Exception as e:

            print(e)

            stats.error_occurred()

    stats.print_report()


if __name__ == "__main__":
    main()