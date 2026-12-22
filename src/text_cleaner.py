
import re


def clean_resume_text(text):
    """
    Clean extracted resume text.

    Removes extra spaces, unnecessary blank lines,
    repeated headers and standalone page numbers.
    """

    # Handle empty input
    if not text or not text.strip():
        return ""

    # Split text into individual lines
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        # Remove leading and trailing spaces
        line = line.strip()

        # Skip empty lines
        if not line:
            continue

        # Remove standalone page numbers
        if re.fullmatch(r"page\s*\d+|[-–]?\s*\d+\s*[-–]?", line, re.IGNORECASE):
            continue

        # Remove repeated resume headers
        if line.lower() in ["resume", "curriculum vitae", "cv"]:
            continue

        # Replace multiple spaces with a single space
        line = re.sub(r"\s+", " ", line)

        cleaned_lines.append(line)

    # Join cleaned lines
    cleaned_text = "\n".join(cleaned_lines)

    return cleaned_text
