
import pymupdf
from pathlib import Path


def read_resume(file_path):
    """
    Read resume content from PDF or TXT files.

    Args:
        file_path: Location of the resume file.

    Returns:
        Extracted text from the resume.
    """

    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Resume file not found: {file_path}"
        )

    # Read PDF files
    if file_path.suffix.lower() == ".pdf":

        extracted_text = []

        with pymupdf.open(file_path) as document:

            for page in document:
                page_text = page.get_text()
                extracted_text.append(page_text)

        resume_text = "\n".join(extracted_text)

    # Read TXT files
    elif file_path.suffix.lower() == ".txt":

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:
            resume_text = file.read()

    else:
        raise ValueError(
            "Unsupported file format. Use PDF or TXT."
        )

    # Check whether the file contains readable text
    if not resume_text.strip():
        raise ValueError(
            "No text found. The PDF may be scanned "
            "or the resume file may be empty."
        )

    return resume_text
