# AI Resume Analyzer – Resume Input Handling

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PyMuPDF](https://img.shields.io/badge/PDF-PyMuPDF-green.svg)
![Tokenizer](https://img.shields.io/badge/Tokenizer-tiktoken-orange.svg)
![Status](https://img.shields.io/badge/Project-Completed-success.svg)

## 1. Project Overview

This project implements the resume input-handling component of an AI Resume Analyzer.

The application reads resumes in PDF and TXT formats, extracts their text, cleans unnecessary formatting, and calculates character and token counts for each resume.

It also handles different input and PDF error scenarios, including:

- Empty PDFs
- Image-based scanned PDFs
- Corrupt or invalid PDFs
- Zero-byte files
- Password-protected PDFs
- Empty TXT files
- Unsupported file formats

The application processes all available resumes without stopping when an individual file produces an error.

This project was developed as part of the **Prompt Engineering – Week 4, Day 4, First Half, Task 1: Resume Input Handling** assignment.

## 2. Project Objectives

- Create a Git feature branch named `feature/resume-analyzer`.
- Collect 8 dummy sample resumes in PDF and TXT formats.
- Implement a reusable `read_resume(path)` function.
- Extract PDF text using PyMuPDF.
- Read plain-text resume files.
- Clean extra spaces, common resume headers, and page-number labels.
- Detect repeated page-edge headers and footers.
- Preserve candidate information on the first page.
- Calculate character counts for each resume.
- Calculate token counts using `tiktoken`.
- Detect empty, scanned, corrupt, zero-byte, and password-protected PDFs.
- Display clear error messages without stopping the complete processing operation.

## 3. Technologies Used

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

## 4. Project Structure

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

## 5. Dataset Description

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

## 6. Implementation Details

### 6.1 Resume Text Extraction

Implemented in `src/resume_reader.py`.

The `read_resume(file_path)` function:

- Checks whether the input file exists.
- Checks whether the input path is a valid file.
- Detects zero-byte files before attempting extraction.
- Identifies the file format using its extension.
- Extracts PDF text using PyMuPDF.
- Checks whether a PDF is password protected.
- Reads TXT files using UTF-8 encoding.
- Detects PDFs without extractable text.
- Distinguishes empty PDFs from image-based scanned PDFs when embedded images are detected.
- Detects and reports corrupt or invalid PDF files.
- Handles invalid text encoding in TXT files.
- Removes detected repeated page-edge lines from subsequent PDF pages.

### 6.2 Text Cleaning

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
- Preserves other meaningful numeric information, although standalone one-to-three-digit lines may be treated as page numbers.

### 6.3 Repeated Header and Footer Handling

Implemented in `src/resume_reader.py` through:

`remove_repeated_page_headers(page_texts)`

The function:

1. Examines the top and bottom three lines of every PDF page.
2. Identifies identical non-empty lines appearing at page edges.
3. Uses a set to prevent overlapping top and bottom sections from being counted twice on the same page.
4. Counts repeated edge lines across all pages, including the first page.
5. Identifies lines appearing at page edges on at least two pages.
6. Preserves the entire first page.
7. Removes matching repeated edge lines from subsequent pages.

**Important:** The first page is preserved to protect candidate information such as the candidate's name, email address, and contact details.

The repeated-header detection uses:

```python
for lines in page_lines:
```

This ensures page 1 is included when counting repeated lines. The cleaning process still explicitly preserves the first page:

```python
if page_index == 0:
    cleaned_pages.append("\n".join(lines))
    continue
```

This approach allows repeated headers to be detected in a two-page PDF while retaining the first page's content.

**Example test input:**

```text
Page 1:
Kalyana Sundar
kalyana@example.com
Python Developer
Experience

Page 2:
Kalyana Sundar
kalyana@example.com
Python Developer
Certifications
AWS Cloud Practitioner
```

**Expected behaviour:**

- Page 1 remains unchanged.
- Matching repeated edge lines are removed from page 2.
- The first page's candidate information is preserved.
- Non-repeated content on later pages is retained.

### 6.4 Character and Token Counting

Implemented in `main.py`.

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

## 7. Error Handling

The application handles different input and PDF extraction errors.

| Error scenario | Error message |
|---|---|
| Empty PDF | No text found - empty PDF. |
| Image-based scanned PDF | No text found - scanned file. OCR is required to read this PDF. |
| Corrupt PDF | Unable to read PDF - corrupt or invalid PDF file. |
| Zero-byte PDF | Resume file is empty (0 bytes). |
| Password-protected PDF | Unable to read PDF - password protected. |
| Empty TXT | Resume file is empty. |
| Missing file | Resume file not found |
| Unsupported file format | Unsupported file format. Use PDF or TXT. |
| Invalid TXT encoding | Unable to read TXT file - invalid text encoding. |

The main processing function uses exception handling to ensure that one problematic resume does not interrupt the remaining resume processing.

Password-protected PDF detection is implemented using PyMuPDF's `document.needs_pass` property.

## 8. Installation and Execution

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

## 9. Actual Execution Results

The application was executed using 12 files:

- 8 valid sample resumes.
- 1 empty PDF.
- 1 image-based scanned PDF.
- 1 corrupt PDF.
- 1 zero-byte PDF.

### 9.1 Resume Analysis Report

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

### 9.2 Error-Handling Results

```text
corrupt_resume.pdf: Error - Unable to read PDF - corrupt or invalid PDF file.

empty_resume.pdf: Error - No text found - empty PDF.

scanned_resume.pdf: Error - No text found - scanned file. OCR is required to read this PDF.

zero_byte_resume.pdf: Error - Resume file is empty (0 bytes).
```

### 9.3 Final Execution Summary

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

**Execution result:** 8 valid resumes were successfully processed, and all 4 error test files produced the expected error categories. The application completed without crashing.

## 10. Multi-Page PDF Regression Test

A separate regression test verifies that candidate details on the first page are not removed when repeated headers are detected.

Test scenarios:

1. Preserve candidate name and email on page 1.
2. Detect repeated candidate details on subsequent pages.
3. Remove matching repeated edge lines from later pages.
4. Preserve non-repeated content.
5. Prevent overlapping top and bottom sections from being counted twice.

**Two-page regression test command:**

```powershell
python -c "from src.resume_reader import remove_repeated_page_headers; pages=['Kalyana Sundar\nkalyana@example.com\nPython Developer\nExperience','Kalyana Sundar\nkalyana@example.com\nPython Developer\nCertifications\nAWS Cloud Practitioner\nProjects']; result=remove_repeated_page_headers(pages); print('\n--- PAGE 1 ---\n'+result[0]); print('\n--- PAGE 2 ---\n'+result[1])"
```

**Result: Passed.**

- Page 1 remains unchanged.
- Repeated edge lines are removed from page 2.
- Remaining page 2 content is preserved.

The regression test confirmed that including all pages in repeated-line detection fixes the two-page resume header-removal issue.

## 11. Git and GitHub Version Control

**GitHub Repository:**

https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling

**Development branch:**

```text
feature/resume-analyzer
```

**Latest code fix commit:**

```text
e97e3e3 Fix repeated header detection across all PDF pages
```

**Git commands used:**

```powershell
git add src/resume_reader.py
git commit -m "Fix repeated header detection across all PDF pages"
git push origin feature/resume-analyzer
```

**Push result:**

```text
c336b7c..e97e3e3  feature/resume-analyzer -> feature/resume-analyzer
```

The latest resume-reader fix was successfully pushed to the remote development branch.

## 12. Key Learnings

Through this project, I learned:

1. How to extract text from PDF and TXT documents using Python.
2. How to use PyMuPDF for PDF text extraction and image detection.
3. How to clean extracted text using regular expressions.
4. How to preserve meaningful information while removing page-number labels.
5. How to detect repeated page-edge headers and footers.
6. How to preserve first-page candidate information in multi-page documents.
7. How to calculate character counts and tokenizer-based token counts.
8. How to use `tiktoken` for tokenization.
9. How to handle empty, scanned, corrupt, and zero-byte PDF files.
10. How to detect password-protected PDFs.
11. How to use exception handling to prevent an entire batch process from stopping.
12. How to organize a Python project using reusable modules.
13. How to manage project changes using Git branches and commits.
14. How to test and fix a regression issue in multi-page PDF processing.

## 13. Limitations

- OCR functionality is not implemented. Scanned PDFs are detected, but their image contents cannot be extracted as text.
- Scanned PDF detection relies on embedded image detection when no extractable text is found. It may not identify every possible scanned-document format.
- Repeated header and footer removal is limited to identical lines appearing in the first or last three lines of PDF pages.
- The first PDF page is intentionally preserved to protect candidate information.
- Repeated meaningful content at the edges of multiple pages could potentially be removed if it appears identically on multiple pages.
- Standalone one-to-three-digit lines are treated as page numbers, so meaningful standalone numbers in that format could also be removed.
- Token counts depend on the selected tokenizer encoding (`cl100k_base`).
- Password-protected PDFs are detected, but password entry and decryption are not implemented.

## 14. Project Status

**Completed**

Implemented and tested:

- PDF and TXT resume extraction.
- Resume text cleaning.
- Page-number removal.
- Repeated page-edge header and footer detection.
- First-page candidate information preservation.
- Two-page PDF regression test.
- Character counting.
- Token counting using `tiktoken`.
- Empty PDF detection.
- Scanned PDF detection.
- Corrupt PDF handling.
- Zero-byte PDF handling.
- Batch processing with exception handling.
- Git commit and remote branch push.

Password-protected PDF detection is implemented in the resume reader. A separate password-protected test file has not been included in the reported 12-file execution results.

---

**Author:** Kalyana Sundar

**Assignment:** Prompt Engineering – Week 4, Day 4, First Half, Task 1

**Project:** AI Resume Analyzer – Resume Input Handling