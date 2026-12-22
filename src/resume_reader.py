
import pymupdf
from pathlib import Path
from collections import Counter


def remove_repeated_page_headers(page_texts):
    """
    Remove identical lines repeated in the top or bottom
    three lines across multiple PDF pages.

    Preserve the first page because it may contain
    important candidate details such as name and email.
    """

    if len(page_texts) < 2:
        return page_texts

    page_lines = [
        text.splitlines()
        for text in page_texts
    ]

    repeated_lines = []

    # Identify repeated edge lines on pages after page 1.
    for lines in page_lines[1:]:

        edge_lines = set(
            line.strip()
            for line in lines[:3] + lines[-3:]
            if line.strip()
        )

        repeated_lines.extend(edge_lines)

    line_counts = Counter(repeated_lines)

    repeated_headers = {
        line
        for line, count in line_counts.items()
        if count >= 2
    }

    cleaned_pages = []

    for page_index, lines in enumerate(page_lines):

        # Always preserve the first page.
        if page_index == 0:
            cleaned_pages.append("\n".join(lines))
            continue

        cleaned_lines = []

        for index, line in enumerate(lines):

            is_edge = (
                index < 3 or
                index >= len(lines) - 3
            )

            if (
                is_edge and
                line.strip() in repeated_headers
            ):
                continue

            cleaned_lines.append(line)

        cleaned_pages.append(
            "\n".join(cleaned_lines)
        )

    return cleaned_pages


def read_resume(file_path):
    """
    Read resume content from PDF or TXT files.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Resume file not found: {file_path}"
        )

    if not file_path.is_file():
        raise ValueError(
            f"Invalid file path: {file_path}"
        )

    # Check zero-byte files
    if file_path.stat().st_size == 0:
        raise ValueError(
            "Resume file is empty (0 bytes)."
        )

    # Read PDF files
    if file_path.suffix.lower() == ".pdf":

        try:

            with pymupdf.open(file_path) as document:

                # Check whether PDF is password protected
                if document.needs_pass:
                    raise ValueError(
                        "Unable to read PDF - password protected."
                    )

                page_texts = []
                has_images = False

                for page in document:

                    page_texts.append(
                        page.get_text()
                    )

                    if page.get_images(full=True):
                        has_images = True

                # Check whether PDF has extractable text
                resume_text = "\n".join(page_texts)

                if not resume_text.strip():

                    if has_images:
                        raise ValueError(
                            "No text found - scanned file. "
                            "OCR is required to read this PDF."
                        )

                    raise ValueError(
                        "No text found - empty PDF."
                    )

                # Remove repeated page headers and footers
                cleaned_pages = remove_repeated_page_headers(
                    page_texts
                )

                resume_text = "\n".join(cleaned_pages)

        except ValueError:
            raise

        except Exception as error:
            raise ValueError(
                "Unable to read PDF - corrupt or invalid PDF file."
            ) from error

    # Read TXT files
    elif file_path.suffix.lower() == ".txt":

        try:
            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:
                resume_text = file.read()

        except UnicodeDecodeError as error:
            raise ValueError(
                "Unable to read TXT file - invalid text encoding."
            ) from error

        if not resume_text.strip():
            raise ValueError(
                "Resume file is empty."
            )

    else:
        raise ValueError(
            "Unsupported file format. Use PDF or TXT."
        )

    return resume_text
