
import pymupdf
from pathlib import Path


DATA_FOLDER = Path("data")

# Create an empty PDF
empty_pdf = pymupdf.open()
empty_pdf.new_page()

empty_pdf.save(DATA_FOLDER / "empty_resume.pdf")
empty_pdf.close()

# Create a PDF with no embedded text
scanned_pdf = pymupdf.open()
scanned_pdf.new_page()

scanned_pdf.save(DATA_FOLDER / "scanned_resume.pdf")
scanned_pdf.close()

print("Empty PDF created successfully.")
print("Scanned PDF test file created successfully.")
