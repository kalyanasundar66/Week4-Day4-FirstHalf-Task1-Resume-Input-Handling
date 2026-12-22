# AI Resume Analyzer – Resume Input Handling

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PyMuPDF](https://img.shields.io/badge/PDF-PyMuPDF-green.svg)
![Tokenizer](https://img.shields.io/badge/Tokenizer-tiktoken-orange.svg)
![Status](https://img.shields.io/badge/Project-Completed-success.svg)

## Project Overview

This project implements the resume input-handling component of an AI Resume Analyzer.

The application reads resumes in PDF and TXT formats, extracts their text, cleans unnecessary formatting, and calculates character and token counts for each resume.

It also handles different PDF error scenarios, including:

- Empty PDFs
- Image-based scanned PDFs
- Corrupt or invalid PDFs
- Zero-byte PDF files

The application processes all available resumes without stopping when an individual file produces an error.

This project was developed as part of the **Prompt Engineering – Week 4, Day 4, First Half, Task 1: Resume Input Handling** assignment.

## Project Objectives

- Create a Git feature branch named `feature/resume-analyzer`.
- Collect and process 8 sample resumes in PDF and TXT formats.
- Implement a reusable `read_resume(path)` function.
- Extract PDF text using PyMuPDF.
- Read plain-text resume files.
- Clean extra spaces, common resume headers, and page-number labels.
- Remove repeated page-edge headers and footers across PDF pages.
- Preserve meaningful numbers such as years and phone numbers.
- Calculate character counts for each resume.
- Calculate token counts using `tiktoken`.
- Detect empty, scanned, corrupt, and zero-byte PDF files.
- Display clear error messages without stopping the complete processing operation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF | PDF text extraction and image detection |
| tiktoken | Token counting |
| Regular Expressions | Text cleaning |
| pathlib | File and directory handling |
| collections.Counter | Repeated page-header detection |
| Git | Version control |
| GitHub | Repository hosting |

## Project Structure

```text
Resume Input Handling/
│
├── data/
│   ├── resume_01.pdf
│   ├── resume_02.pdf
│   ├── resume_03.pdf
│   ├── resume_04.pdf
│   ├── resume_05.txt
│   ├── resume_06.txt
│   ├── resume_07.txt
│   ├── resume_08.txt
│   ├── empty_resume.pdf
│   ├── scanned_resume.pdf
│   ├── corrupt_resume.pdf
│   └── zero_byte_resume.pdf
│
├── src/
│   ├── __init__.py
│   ├── resume_reader.py
│   └── text_cleaner.py
│
├── create_sample_pdfs.py
├── create_test_pdfs.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset Description

The project contains 8 dummy sample resumes and 4 additional files for testing error-handling functionality.

| File | Format | Purpose |
|---|---|---|
| resume_01.pdf | PDF | Sample resume 1 |
| resume_02.pdf | PDF | Sample resume 2 |
| resume_03.pdf | PDF | Sample resume 3 |
| resume_04.pdf | PDF | Sample resume 4 |
| resume_05.txt | TXT | Sample resume 5 |
| resume_06.txt | TXT | Sample resume 6 |
| resume_07.txt | TXT | Sample resume 7 |
| resume_08.txt | TXT | Sample resume 8 |
| empty_resume.pdf | PDF | Empty PDF test |
| scanned_resume.pdf | PDF | Image-based scanned PDF test |
| corrupt_resume.pdf | PDF | Invalid or corrupt PDF test |
| zero_byte_resume.pdf | PDF | Zero-byte file test |

All sample resumes use dummy information for project testing.

## Implementation Details

### 1. Resume Text Extraction

Implemented in `src/resume_reader.py`.

The `read_resume(file_path)` function:

- Checks whether the input file exists.
- Checks whether the input path is a file.
- Detects zero-byte files before attempting extraction.
- Identifies the file format using its extension.
- Extracts PDF text using PyMuPDF.
- Reads TXT files using UTF-8 encoding.
- Detects PDFs without extractable text.
- Distinguishes empty PDFs from image-based scanned PDFs when embedded images are detected.
- Detects and reports corrupt or invalid PDF files.
- Handles invalid text encoding in TXT files.
- Removes repeated lines found in the top or bottom three lines across multiple PDF pages.

### 2. Text Cleaning

Implemented in `src/text_cleaner.py`.

The `clean_resume_text(text)` function performs the following operations:

- Removes leading and trailing spaces.
- Removes unnecessary blank lines.
- Normalizes multiple spaces.
- Removes common resume header labels:
  - Resume
  - CV
  - Curriculum Vitae
- Removes page-number formats such as:
  - `Page 1`
  - `Page 1 of 2`
  - `Page 2/3`
  - `1`
  - `- 2 -`
  - `2 of 3`
  - `2/3`
- Preserves meaningful numeric information such as years and phone numbers.
- Removes repeated page-edge headers and footers through the PDF extraction module.

**Example input:**

```text
Resume

2021
9876543210

Page 1 of 2

Python Developer

Page 2/2
```

**Cleaned output:**

```text
2021
9876543210
Python Developer
```

### 3. Character and Token Counting

Implemented in `main.py`.

The application calculates:

**Character count**

The total number of characters in the cleaned resume text.

```python
character_count = len(cleaned_text)
```

**Token count**

The number of tokens generated using the `tiktoken` tokenizer.

Tokenizer configuration:

```python
encoding = tiktoken.get_encoding("cl100k_base")
```

Token counting function:

```python
def count_tokens(text):
    return len(encoding.encode(text))
```

The application uses the `cl100k_base` encoding instead of approximate whitespace-based word counting.

### 4. Error Handling

The application handles different input and PDF extraction errors.

| Error scenario | Error message |
|---|---|
| Empty PDF | No text found - empty PDF. |
| Image-based scanned PDF | No text found - scanned file. OCR is required to read this PDF. |
| Corrupt PDF | Unable to read PDF - corrupt or invalid PDF file. |
| Zero-byte PDF | Resume file is empty (0 bytes). |
| Empty TXT | Resume file is empty. |
| Missing file | Resume file not found |
| Unsupported file format | Unsupported file format. Use PDF or TXT. |

The main processing function uses exception handling to ensure that one problematic resume does not interrupt the remaining resume processing.

## Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling.git
```

### Step 2: Navigate to the project directory

```bash
cd Week4-Day4-FirstHalf-Task1-Resume-Input-Handling
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python main.py
```

## Actual Execution Results

The application was successfully executed using 12 files:

- 8 valid sample resumes
- 1 empty PDF
- 1 image-based scanned PDF
- 1 corrupt PDF
- 1 zero-byte PDF

### Resume Analysis Report

| Resume | Format | Characters | Tokens |
|---|---|---:|---:|
| resume_01.pdf | PDF | 356 | 81 |
| resume_02.pdf | PDF | 304 | 67 |
| resume_03.pdf | PDF | 326 | 76 |
| resume_04.pdf | PDF | 314 | 67 |
| resume_05.txt | TXT | 384 | 86 |
| resume_06.txt | TXT | 348 | 83 |
| resume_07.txt | TXT | 318 | 68 |
| resume_08.txt | TXT | 298 | 66 |
| **Total** | **8 resumes** | **2,648** | **594** |

### Error-Handling Results

```text
corrupt_resume.pdf: Error - Unable to read PDF - corrupt or invalid PDF file.

empty_resume.pdf: Error - No text found - empty PDF.

scanned_resume.pdf: Error - No text found - scanned file. OCR is required to read this PDF.

zero_byte_resume.pdf: Error - Resume file is empty (0 bytes).
```

### Final Execution Summary

```text
=================================================================
                  AI RESUME ANALYZER
=================================================================

RESUME ANALYSIS REPORT
-----------------------------------------------------------------
corrupt_resume.pdf: Error - Unable to read PDF - corrupt or invalid PDF file.
empty_resume.pdf: Error - No text found - empty PDF.
resume_01.pdf: 356 characters, 81 tokens
resume_02.pdf: 304 characters, 67 tokens
resume_03.pdf: 326 characters, 76 tokens
resume_04.pdf: 314 characters, 67 tokens
resume_05.txt: 384 characters, 86 tokens
resume_06.txt: 348 characters, 83 tokens
resume_07.txt: 318 characters, 68 tokens
resume_08.txt: 298 characters, 66 tokens
scanned_resume.pdf: Error - No text found - scanned file. OCR is required to read this PDF.
zero_byte_resume.pdf: Error - Resume file is empty (0 bytes).

=================================================================
                  ANALYSIS SUMMARY
=================================================================
Total files processed: 12
Successful resumes: 8
Failed resumes: 4
-----------------------------------------------------------------
Total characters: 2648
Total tokens: 594
=================================================================
                 ANALYSIS COMPLETED
=================================================================
```

## Execution Summary

| Metric | Actual Result |
|---|---:|
| Total files processed | 12 |
| Successfully processed resumes | 8 |
| Failed files | 4 |
| Total characters | 2,648 |
| Total tokens | 594 |
| Application crash | No |

**Result:** All 8 valid resumes were successfully processed, and all 4 invalid or unreadable PDF test cases produced appropriate error messages. The application completed without crashing.

## Key Learnings

Through this project, I learned:

1. How to extract text from PDF and TXT documents using Python.
2. How to use PyMuPDF for PDF text extraction and image detection.
3. How to clean extracted text using regular expressions.
4. How to preserve meaningful numeric information while removing page-number labels.
5. How to detect repeated page-edge headers and footers.
6. How to calculate character counts and tokenizer-based token counts.
7. How to use `tiktoken` for tokenization.
8. How to handle empty, scanned, corrupt, and zero-byte PDF files.
9. How to use exception handling to prevent an entire batch process from stopping.
10. How to organize a Python project using reusable modules.
11. How to manage project changes using Git and GitHub.

## Limitations

- OCR functionality is not implemented. Scanned PDFs are detected but their image contents cannot be extracted as text.
- Scanned PDF detection relies on embedded image detection when no extractable text is found. It may not identify every possible scanned-document format.
- Repeated header and footer removal is limited to identical lines appearing in the first or last three lines of multiple PDF pages.
- Standalone one-to-three-digit lines are treated as page numbers, so meaningful standalone numbers in that format could also be removed.
- Token counts depend on the selected tokenizer encoding (`cl100k_base`).

## GitHub Repository

**Repository:** [Week4-Day4-FirstHalf-Task1-Resume-Input-Handling](https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling)

**Development Branch:** `feature/resume-analyzer`

## Project Status

**Completed**

Implemented and verified:

- PDF and TXT resume extraction
- Resume text cleaning
- Page-number removal
- Repeated page-edge header and footer removal
- Character counting
- Token counting using `tiktoken`
- Empty PDF detection
- Scanned PDF detection
- Corrupt PDF handling
- Zero-byte PDF handling
- Batch processing with exception handling

---

**Author:** Kalyana Sundar

**Assignment:** Prompt Engineering – Week 4, Day 4, First Half, Task 1

**Project Topic:** Resume Input Handling
