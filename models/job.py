from dataclasses import dataclass

@dataclass
class Job:

    company: str
    recruiter: str
    recruiter_email: str
    title: str
    description: str      # NEW
    location: str
    posted_time: str
    source: str