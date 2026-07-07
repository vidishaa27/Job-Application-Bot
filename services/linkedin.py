from models.job import Job


class LinkedInService:
    """
    Mock LinkedIn provider.

    In production this could later be replaced by
    another supported job source.
    """

    def fetch_jobs(self):

        jobs = [

            Job(
                company="Google",
                recruiter="John Smith",
                recruiter_email="john@google.com",
                title="Java Backend Developer",
                description="We are looking for a skilled Java Backend Developer to join our team.",
                location="Remote",
                posted_time="2h",
                source="LinkedIn"
            ),

            Job(
                company="Oracle",
                recruiter="Sarah Lee",
                recruiter_email="sarah@oracle.com",
                title="Spring Boot Developer",
                location="Bangalore",
                posted_time="5h",
                source="LinkedIn"
            ),

            Job(
                company="Adobe",
                recruiter="Emily Brown",
                recruiter_email="emily@adobe.com",
                title="Graphic Designer",
                location="Delhi",
                posted_time="1h",
                source="LinkedIn"
            )

        ]

        return jobs