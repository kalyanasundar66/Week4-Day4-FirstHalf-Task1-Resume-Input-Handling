
import re


def clean_resume_text(text):
    """
    Clean resume text while preserving meaningful numbers.
    """

    if not text or not text.strip():
        return ""

    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Remove page labels: Page 1, Page 1 of 2, Page 2/3
        if re.fullmatch(
            r"page\s+\d+(\s+of\s+\d+|/\d+)?",
            line,
            re.IGNORECASE
        ):
            continue

        # Remove page numbers: 1, 2, 3
        if re.fullmatch(r"\d{1,3}", line):
            continue

        # Remove formatted page numbers: - 2 -, -- 3 --
        if re.fullmatch(r"[-–—]\s*\d{1,3}\s*[-–—]", line):
            continue

        # Remove page numbers: 2 of 3
        if re.fullmatch(
            r"\d{1,3}\s+of\s+\d{1,3}",
            line,
            re.IGNORECASE
        ):
            continue

        # Remove page numbers: 2/3
        if re.fullmatch(r"\d{1,3}\s*/\s*\d{1,3}", line):
            continue

        # Remove common resume headings
        if line.lower() in [
            "resume",
            "cv",
            "curriculum vitae"
        ]:
            continue

        # Normalize extra spaces
        line = re.sub(r"\s+", " ", line)

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)
