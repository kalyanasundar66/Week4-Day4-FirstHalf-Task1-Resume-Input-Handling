
import pymupdf
from pathlib import Path


DATA_FOLDER = Path("data")
DATA_FOLDER.mkdir(exist_ok=True)


# Create an empty PDF
empty_document = pymupdf.open()
empty_document.new_page()

empty_document.save(
    DATA_FOLDER / "empty_resume.pdf"
)

empty_document.close()

print("Empty PDF created successfully.")


# Create an image-based scanned PDF
source_document = pymupdf.open()
source_page = source_document.new_page()

source_page.insert_text(
    (50, 100),
    "DUMMY SCANNED RESUME",
    fontsize=20
)

source_page.insert_text(
    (50, 150),
    "Candidate: Sample Candidate",
    fontsize=12
)

source_page.insert_text(
    (50, 180),
    "Skills: Python, SQL, Data Analysis",
    fontsize=12
)

# Convert the page into an image
pixmap = source_page.get_pixmap(
    matrix=pymupdf.Matrix(2, 2)
)

image_bytes = pixmap.tobytes("png")


# Create PDF containing only the image
scanned_document = pymupdf.open()

scanned_page = scanned_document.new_page()

scanned_page.insert_image(
    scanned_page.rect,
    stream=image_bytes
)

scanned_document.save(
    DATA_FOLDER / "scanned_resume.pdf"
)

scanned_document.close()
source_document.close()

print("Image-based scanned PDF created successfully.")
