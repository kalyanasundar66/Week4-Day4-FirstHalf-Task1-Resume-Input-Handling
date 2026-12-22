# AI Resume Analyzer – Resume Input Handling

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PyMuPDF](https://img.shields.io/badge/PDF-PyMuPDF-green.svg)
![Tokenizer](https://img.shields.io/badge/Tokenizer-tiktoken-orange.svg)
![Status](https://img.shields.io/badge/Project-Completed-success.svg)

## Project Overview

This project implements the resume input-handling component of an AI Resume Analyzer.

It reads resumes in PDF and TXT formats, extracts their text, cleans unnecessary formatting, and calculates character and token counts for each resume.

The application also handles empty PDFs and scanned PDFs without extractable text by displaying clear and separate error messages.

This project was developed as part of the **Prompt Engineering – Week 4, Day 4, First Half, Task 1: Resume Input Handling** assignment.

## Objectives

- Create a Git feature branch named `feature/resume-analyzer`.
- Collect and process 8 sample resumes in PDF and TXT formats.
- Extract text from PDF files using PyMuPDF.
- Read plain-text resume files.
- Clean unnecessary spaces, common resume headers, and page-number labels.
- Preserve meaningful numeric information such as years and phone numbers.
- Calculate character counts for each resume.
- Calculate token counts using the `tiktoken` tokenizer.
- Handle empty and scanned PDFs with clear error messages.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyMuPDF | PDF text extraction |
| tiktoken | Token counting |
| Regular Expressions | Text cleaning |
| pathlib | File and directory handling |
| Git and GitHub | Version control |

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
│   └── scanned_resume.pdf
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

The project uses 8 dummy sample resumes and 2 additional PDF files for error-handling tests.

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

All sample resumes contain dummy information for project testing.

## Implementation Details

### 1. Resume Text Extraction

Implemented in `src/resume_reader.py`.

The `read_resume(file_path)` function:

- Checks whether the input file exists.
- Identifies the file format using its extension.
- Extracts text from PDF files using PyMuPDF.
- Reads TXT files using UTF-8 encoding.
- Detects PDFs without extractable text.
- Distinguishes image-based scanned PDFs from empty PDFs when embedded images are detected.
- Displays clear error messages for unsupported or unreadable files.

### 2. Text Cleaning

Implemented in `src/text_cleaner.py`.

The `clean_resume_text(text)` function performs the following operations:

- Removes leading and trailing spaces.
- Removes unnecessary blank lines.
- Removes repeated spaces within lines.
- Removes common resume header labels such as `Resume`, `CV`, and `Curriculum Vitae`.
- Removes standalone page-number labels such as `Page 1`, `Page 1 of 2`, and `Page 2/2`.
- Preserves meaningful numbers such as years and phone numbers.

**Example:**

Input:

```text
Resume

2021
9876543210

Page 1 of 2

Python Developer

Page 2/2
```

Cleaned output:

```text
2021
9876543210
Python Developer
```

### 3. Character and Token Counting

Implemented in `main.py`.

The application calculates:

- **Character count:** Number of characters in the cleaned resume text.
- **Token count:** Number of tokens generated using the `tiktoken` tokenizer.

Tokenizer configuration:

```python
encoding = tiktoken.get_encoding("cl100k_base")
```

Token counting:

```python
def count_tokens(text):
    return len(encoding.encode(text))
```

The `cl100k_base` encoding provides tokenizer-based counts rather than approximate word counts.

### 4. Error Handling

The application handles the following cases:

| Scenario | Expected message |
|---|---|
| Empty PDF | No text found - empty PDF. |
| Image-based scanned PDF | No text found - scanned file. OCR is required to read this PDF. |
| Empty TXT file | Resume file is empty. |
| Missing file | Resume file not found |
| Unsupported format | Unsupported file format. Use PDF or TXT. |

The application continues processing the remaining resumes when an individual file produces an error.

**Note:** OCR is not implemented. Image-based PDFs without extractable text are detected and reported rather than converted into text.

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

The application successfully processed all 8 sample resumes.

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
empty_resume.pdf: Error - No text found - empty PDF.

scanned_resume.pdf: Error - No text found - scanned file.
OCR is required to read this PDF.
```

### Execution Summary

```text
=================================================================
                  AI RESUME ANALYZER
=================================================================

RESUME ANALYSIS REPORT
-----------------------------------------------------------------
empty_resume.pdf: Error - No text found - empty PDF.
resume_01.pdf: 356 characters, 81 tokens
resume_02.pdf: 304 characters, 67 tokens
resume_03.pdf: 326 characters, 76 tokens
resume_04.pdf: 314 characters, 67 tokens
resume_05.txt: 384 characters, 86 tokens
resume_06.txt: 348 characters, 83 tokens
resume_07.txt: 318 characters, 68 tokens
resume_08.txt: 298 characters, 66 tokens
scanned_resume.pdf: Error - No text found - scanned file.
OCR is required to read this PDF.

=================================================================
                 ANALYSIS COMPLETED
=================================================================
```

## Key Learnings

Through this project, I learned:

1. How to extract text from PDF and TXT documents using Python.
2. How to clean extracted text using regular expressions.
3. How to preserve meaningful numeric information while removing page-number labels.
4. How to calculate character counts and tokenizer-based token counts.
5. How to use PyMuPDF to inspect PDF text and embedded images.
6. How to handle empty files and scanned PDFs without stopping the entire application.
7. How to organize a Python project into reusable modules.
8. How to use Git branches and commits to manage project changes.

## Limitations

- OCR functionality is not implemented.
- Image-based scanned PDFs are detected but their contents cannot be extracted.
- PDF header and footer removal is limited to common header labels and standalone page-number patterns.
- Token counts depend on the selected tokenizer encoding (`cl100k_base`).

## GitHub Repository

**Repository:** [Week4-Day4-FirstHalf-Task1-Resume-Input-Handling](https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling)

**Development branch:** `feature/resume-analyzer`

## Project Status

**Completed:** PDF and TXT extraction, text cleaning, character counting, tokenizer-based token counting, and empty/scanned PDF error handling.

---

**Author:** Kalyana Sundar

**Project:** Prompt Engineering – Week 4, Day 4, First Half, Task 1

**Topic:** Resume Input Handling
