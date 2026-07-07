import os


def validate_resume(path):
    """
    Checks whether the resume file exists.

    Args:
        path (str): Path to the resume file.

    Raises:
        FileNotFoundError: If the resume file does not exist.
    """

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Resume not found at: {path}"
        )

    print(f"✅ Resume found: {path}")