
import pymupdf
from pathlib import Path


def read_resume(file_path):
    """
    Read resume content from PDF or TXT files.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty or scanned.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Resume file not found: {file_path}"
        )

    # Read PDF files
    if file_path.suffix.lower() == ".pdf":

        extracted_text = []
        has_images = False

        with pymupdf.open(file_path) as document:

            for page in document:
                page_text = page.get_text()
                extracted_text.append(page_text)

                if page.get_images(full=True):
                    has_images = True

        resume_text = "\n".join(extracted_text)

        # Distinguish scanned and empty PDFs
        if not resume_text.strip():

            if has_images:
                raise ValueError(
                    "No text found - scanned file. "
                    "OCR is required to read this PDF."
                )

            raise ValueError(
                "No text found - empty PDF."
            )

    # Read TXT files
    elif file_path.suffix.lower() == ".txt":

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:
            resume_text = file.read()

        if not resume_text.strip():
            raise ValueError("Resume file is empty.")

    else:
        raise ValueError(
            "Unsupported file format. Use PDF or TXT."
        )

    return resume_text
