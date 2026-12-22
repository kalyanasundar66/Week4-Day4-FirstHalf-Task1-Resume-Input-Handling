# AI Resume Analyzer – Resume Input Handling

![Python](https://img.shields.io/badge/Python-3.x-blue)
![PyMuPDF](https://img.shields.io/badge/PyMuPDF-PDF%20Extraction-green)
![Status](https://img.shields.io/badge/Project-Completed-success)
![Branch](https://img.shields.io/badge/Branch-feature%2Fresume--analyzer-purple)

## 1. Project Overview

The **AI Resume Analyzer – Resume Input Handling** project focuses on extracting, cleaning, and validating resume documents in PDF and TXT formats.

This project is the input-processing module of an AI Resume Analyzer. It uses Python and PyMuPDF to extract resume content, clean unnecessary text, identify empty or scanned PDFs, and calculate character and approximate token counts.

The application processes multiple resume files from a dataset directory and displays individual statistics for each resume.

## 2. Project Objectives

- Collect eight dummy sample resumes in PDF and TXT formats.
- Extract text from PDF files using PyMuPDF.
- Read plain text files using Python file handling.
- Remove unnecessary spaces and blank lines.
- Remove common resume headers and standalone page numbers.
- Handle missing, empty, and scanned PDF files with clear error messages.
- Calculate character and approximate token counts for each resume.
- Validate resume input before further processing.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| PyMuPDF | PDF text extraction and PDF generation |
| Regular Expressions | Text cleaning |
| pathlib | File and directory handling |
| PowerShell | Project execution |
| Git and GitHub | Version control |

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
│   └── scanned_resume.pdf
│
├── src/
│   ├── __init__.py
│   ├── resume_reader.py
│   └── text_cleaner.py
│
├── tests/
│
├── create_sample_pdfs.py
├── create_test_pdfs.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Sample Resume Dataset

Eight dummy resumes were created for testing.

| File | Format | Sample Profile |
|---|---|---|
| resume_01.pdf | PDF | Python Developer |
| resume_02.pdf | PDF | Data Analyst |
| resume_03.pdf | PDF | Machine Learning Engineer |
| resume_04.pdf | PDF | Business Analyst |
| resume_05.txt | TXT | Data Scientist |
| resume_06.txt | TXT | AI Engineer |
| resume_07.txt | TXT | Finance Analyst |
| resume_08.txt | TXT | Healthcare Analyst |

All sample resumes use dummy candidate information.

Two additional PDF files were created for error-handling tests:

- `empty_resume.pdf` – An empty PDF with no extractable text.
- `scanned_resume.pdf` – An image-based PDF containing visible dummy resume content without an embedded text layer.

## 6. Implementation Details

### 6.1 Resume Text Extraction

File: `src/resume_reader.py`

Implemented the `read_resume(file_path)` function.

**PDF extraction:**

- Opens PDF files using `pymupdf.open()`.
- Iterates through individual PDF pages.
- Extracts text using `page.get_text()`.
- Combines extracted page content into a single text string.

**TXT extraction:**

- Opens text files using Python's built-in file handling.
- Reads content using UTF-8 encoding.

**Input validation:**

- Checks whether the resume file exists.
- Supports PDF and TXT formats.
- Rejects unsupported file formats.
- Detects files containing no readable text.
- Raises clear errors for empty PDFs and PDFs without an embedded text layer.

### 6.2 Resume Text Cleaning

File: `src/text_cleaner.py`

Implemented the `clean_resume_text(text)` function.

Cleaning operations include:

1. Removing leading and trailing spaces.
2. Removing unnecessary blank lines.
3. Removing repeated common headers such as Resume, CV, and Curriculum Vitae.
4. Removing standalone page numbers.
5. Replacing multiple spaces with a single space.

Regular expressions are used for whitespace normalization and page-number detection.

### 6.3 Character and Token Counting

File: `main.py`

After extracting and cleaning each resume, the application calculates:

**Character count:**

```python
character_count = len(cleaned_text)
```

**Approximate token count:**

```python
token_count = len(cleaned_text.split())
```

The token count uses whitespace-based splitting. It is an approximate word/token count and is not an exact count from an LLM tokenizer.

### 6.4 Resume Processing

The main application:

1. Finds PDF and TXT files inside the `data` directory.
2. Reads each resume using `read_resume()`.
3. Cleans the extracted content using `clean_resume_text()`.
4. Calculates character and token counts.
5. Displays individual resume statistics.
6. Reports errors for files without readable text.
7. Continues processing the remaining files when an individual file fails.

## 7. Execution Instructions

### Step 1: Clone the Repository

```bash
git clone https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling.git
```

### Step 2: Navigate to the Project

```bash
cd Week4-Day4-FirstHalf-Task1-Resume-Input-Handling
```

### Step 3: Switch to the Feature Branch

```bash
git switch feature/resume-analyzer
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Generate Sample PDF Resumes

```bash
python create_sample_pdfs.py
```

### Step 6: Generate PDF Test Cases

```bash
python create_test_pdfs.py
```

This generates an empty PDF and an image-based PDF without an embedded text layer.

### Step 7: Run the Application

```bash
python main.py
```

## 8. Actual Execution Results

The following results were obtained during project execution.

### 8.1 Successful Resume Processing

| Resume | Format | Characters | Approx. Tokens |
|---|---|---:|---:|
| resume_01.pdf | PDF | 356 | 46 |
| resume_02.pdf | PDF | 304 | 39 |
| resume_03.pdf | PDF | 326 | 39 |
| resume_04.pdf | PDF | 314 | 39 |
| resume_05.txt | TXT | 384 | 47 |
| resume_06.txt | TXT | 348 | 44 |
| resume_07.txt | TXT | 318 | 39 |
| resume_08.txt | TXT | 298 | 37 |
| **Total** | **8 resumes** | **2,648** | **330** |

### 8.2 Error Handling Results

| Test File | Test Scenario | Actual Result |
|---|---|---|
| empty_resume.pdf | Empty PDF | No text found error |
| scanned_resume.pdf | Image-based PDF without text layer | No text found error |

### 8.3 Sample Terminal Output

```text
============================================================
             AI RESUME ANALYZER
              RESUME REPORT
============================================================

empty_resume.pdf: Error - No text found. The PDF may be scanned or the resume file may be empty.

Resume: resume_01.pdf
Characters: 356
Tokens: 46

Resume: resume_02.pdf
Characters: 304
Tokens: 39

Resume: resume_03.pdf
Characters: 326
Tokens: 39

Resume: resume_04.pdf
Characters: 314
Tokens: 39

Resume: resume_05.txt
Characters: 384
Tokens: 47

Resume: resume_06.txt
Characters: 348
Tokens: 44

Resume: resume_07.txt
Characters: 318
Tokens: 39

Resume: resume_08.txt
Characters: 298
Tokens: 37

scanned_resume.pdf: Error - No text found. The PDF may be scanned or the resume file may be empty.

============================================================
             ANALYSIS COMPLETED
============================================================
```

## 9. Testing and Validation

The following scenarios were tested:

| Test Case | Expected Behaviour | Result |
|---|---|---|
| PDF resume extraction | Extract readable PDF content | Passed |
| TXT resume extraction | Read plain text content | Passed |
| Extra whitespace | Normalize unnecessary spaces | Passed |
| Blank lines | Remove unnecessary blank lines | Passed |
| Resume headers | Remove common resume headers | Passed |
| Page numbers | Remove standalone page numbers | Passed |
| Empty PDF | Display no-text error | Passed |
| Image-based scanned PDF | Display no-text error | Passed |
| Multiple resume processing | Process remaining files after an error | Passed |
| Character counting | Display character count | Passed |
| Token counting | Display approximate token count | Passed |

## 10. Error Handling

The application handles the following input-validation scenarios:

- Missing resume files.
- Unsupported file formats.
- Empty PDF files.
- PDFs without an extractable text layer.
- Empty text content.

Example error message:

```text
scanned_resume.pdf: Error - No text found.
The PDF may be scanned or the resume file may be empty.
```

The application does not stop processing other resumes when one file produces an error.

## 11. Limitations

- OCR is not implemented. Image-based scanned PDFs are detected when they contain no extractable text, but their content is not converted into text.
- Token counts are approximate and use whitespace-based splitting rather than a dedicated LLM tokenizer.
- Header removal uses basic matching for common resume headers.
- Page-number removal targets standalone page-number lines.

## 12. Key Learning Outcomes

Through this project, the following concepts were implemented and practiced:

- Document text extraction.
- PDF processing using PyMuPDF.
- Plain-text file handling.
- Text cleaning and preprocessing.
- Regular expressions.
- File-path handling with pathlib.
- Input validation and error handling.
- Character and token counting.
- Modular Python programming.
- Git branching and GitHub version control.

## 13. Git and GitHub

**Repository:** [Week4-Day4-FirstHalf-Task1-Resume-Input-Handling](https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling)

**Development Branch:**

```text
feature/resume-analyzer
```

The project was developed and committed using Git, and the feature branch was pushed to GitHub.

## 14. Author

**Kalyana Sundar**

GitHub: [@kalyanasundar66](https://github.com/kalyanasundar66)

## 15. Project Status

**Completed – Resume Input Handling**

The project implements PDF and TXT resume extraction, text cleaning, input validation, scanned/empty PDF detection, and character and approximate token reporting for eight dummy sample resumes.
