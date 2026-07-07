# List of keywords that define the jobs you're interested in.
KEYWORDS = [
    "Frontend",
    "HTML",
    "CSS",
    "JavaScript",
    "Developer",
    "Contract"
    "Remote"
    "Internship"
]

def get_matching_keywords(text):
    """
    Returns a list of matching keywords.
    """

    text = text.lower()

    matches = [
        keyword
        for keyword in KEYWORDS
        if keyword.lower() in text
    ]

    return matches


def matches(text, minimum_matches=2):
    """
    Returns True only if at least 'minimum_matches'
    keywords are found.
    """

    found = get_matching_keywords(text)

    return len(found) >= minimum_matches