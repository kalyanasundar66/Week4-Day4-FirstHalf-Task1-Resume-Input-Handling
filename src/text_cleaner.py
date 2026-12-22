
import re


def clean_resume_text(text):
    """
    Clean extracted resume text.

    Removes extra spaces, common resume headers,
    and page-number labels while preserving
    ordinary numbers such as years and phone numbers.
    """

    if not text or not text.strip():
        return ""

    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Remove page labels such as:
        # Page 1
        # Page 1 of 2
        # Page 2/3
        if re.fullmatch(
            r"page\s+\d+(\s+of\s+\d+)?",
            line,
            re.IGNORECASE
        ):
            continue

        if re.fullmatch(
            r"page\s+\d+\s*/\s*\d+",
            line,
            re.IGNORECASE
        ):
            continue

        # Remove common resume header labels
        if line.lower() in [
            "resume",
            "curriculum vitae",
            "cv"
        ]:
            continue

        # Normalize multiple spaces
        line = re.sub(r"\s+", " ", line)

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)
