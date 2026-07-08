# Job Application Automation System

Automates the repetitive workflow of finding recruiter job posts on LinkedIn and applying to them via Gmail — so you can spend less time searching, filtering, and emailing, and apply faster to relevant openings.

## Objective

Manually applying to jobs involves logging into LinkedIn, searching posts, filtering by keyword, finding recruiter emails, writing application emails, attaching a resume, sending it, and keeping track of what's been sent. This is slow and often causes delayed applications, which can hurt your chances of getting an interview.

This system automates that entire pipeline end-to-end:

- Reduce manual effort
- Increase application speed
- Keep application emails consistent
- Apply only to relevant, recent postings
- Maintain a structured log of everything submitted (and avoid duplicate applications)

## How It Works

The system runs through five modules in sequence:

```
User Configuration
        │
        ▼
Authentication Module
        │
        ▼
LinkedIn Search Module
        │
        ▼
Recruiter Information Module
        │
        ▼
Gmail Automation Module
        │
        ▼
Application Tracking Module
```

**Workflow:**

1. Read user configuration (credentials, keywords, resume path)
2. Log in to LinkedIn and Gmail
3. Search recent posts (e.g. "Java Developer", "Contract", posted in the last 24 hours)
4. Filter posts by keyword and recency
5. Extract and validate recruiter email addresses, de-duplicating as needed
6. Generate a professional application email
7. Attach the resume
8. Send the email via Gmail
9. Log the submission (recruiter, company, date, job link, status) to prevent duplicate applications

## Project Structure

```
.
├── data/
│   └── applications.csv       # Log of all submitted applications
├── models/
│   └── job.py                 # Job data model
├── services/
│   ├── gmail_api.py           # Gmail authentication + email sending
│   ├── keyword_engine.py      # Keyword/filter matching logic
│   ├── linkedin.py            # LinkedIn login + job search
│   ├── logger.py              # Logging utility
│   ├── parser.py              # Recruiter info parsing/extraction
│   ├── statistics.py          # Application stats/reporting
│   └── validator.py           # Email/data validation
├── templates/
│   └── application.txt        # Email body template
├── config.py                  # App configuration
├── credentials.json           # API/service credentials (not committed)
├── main.py                    # Entry point — runs the full pipeline
├── requirements.txt           # Python dependencies
├── resume.pdf                 # Resume attached to outgoing emails
├── token.json                 # OAuth token cache (not committed)
└── .env                       # Environment variables (not committed)
```

## Modules

| Module | Responsibility |
|---|---|
| **Authentication** | Secure credential handling, session creation/validation, token management for LinkedIn and Gmail |
| **LinkedIn Search** | Search LinkedIn posts by keyword and posting time; extract job title, company, recruiter name/email, description, link, and posting time |
| **Recruiter Info** | Parse recruiter details from posts, validate email format, remove duplicates |
| **Gmail Automation** | Open a Gmail session, populate recipient/subject/body, attach resume, send |
| **Application Tracking** | Store recruiter name, email, company, date, job link, email status, and timestamp for every submission; prevent duplicate sends |

## Search Criteria (default)

- **Primary keyword:** `Java Developer`
- **Secondary keyword:** `Contract`
- **Time window:** Last 24 hours

These are configurable in `config.py`.

## Setup

1. Clone the repository and create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your credentials:
   - Place Gmail API credentials in `credentials.json`
   - Set LinkedIn credentials and other secrets in `.env`
4. Add your resume as `resume.pdf` in the project root.
5. Configure search keywords and other settings in `config.py`.
6. Run the pipeline:
   ```bash
   python main.py
   ```

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python |
| Browser Automation | Selenium / Playwright |
| Email | Gmail API (preferred) or SMTP |
| Parsing | BeautifulSoup |
| Data Storage | SQLite / CSV |
| Configuration | JSON / YAML |
| Logging | Python `logging` module |
| Scheduling | Cron / Windows Task Scheduler |

## Requirements

- Secure credential handling (never commit `.env`, `credentials.json`, or `token.json`)
- Duplicate application prevention via the tracking log
- Modular, extensible design to support additional job portals in the future

## Notes

- Automating logins and scraping on LinkedIn may conflict with LinkedIn's Terms of Service — review LinkedIn's current policies before running this against a live account, and consider using official APIs where available.
- Keep `credentials.json`, `token.json`, and `.env` out of version control (already covered by `.gitignore`).
