# AI Resume Analyzer – Resume Input Handling

## Project Overview

This project implements the resume input handling module of an AI Resume Analyzer. It extracts text from PDF and TXT resume files, cleans the extracted content, and reports the character and approximate token count for each resume.

The project also handles missing files, unsupported formats, empty files, and PDFs without extractable text.

## Project Objectives

- Extract text from PDF resumes using PyMuPDF.
- Read plain text resumes using Python.
- Remove unnecessary spaces, blank lines, common resume headers, and standalone page numbers.
- Handle empty and scanned PDF cases with clear error messages.
- Calculate character counts and approximate token counts.
- Process multiple resumes from a data directory.

## Technologies Used

- Python
- PyMuPDF
- Regular Expressions
- pathlib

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
│   └── resume_08.txt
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

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week4-Day4-FirstHalf-Task1-Resume-Input-Handling.git
```

### 2. Navigate to the project directory

```bash
cd Week4-Day4-FirstHalf-Task1-Resume-Input-Handling
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Execution

Run the application:

```bash
python main.py
```

## Implementation

### 1. Resume Text Extraction

The `read_resume(path)` function:

- Identifies PDF and TXT file formats.
- Extracts PDF content using PyMuPDF.
- Reads TXT files using Python file handling.
- Validates file existence and supported formats.
- Raises a clear error when no readable text is found.

### 2. Resume Text Cleaning

The `clean_resume_text(text)` function:

- Removes extra spaces.
- Removes unnecessary blank lines.
- Removes common resume headers.
- Removes standalone page numbers.

### 3. Resume Statistics

The application reports:

- Resume filename.
- Extracted character count.
- Approximate token count.

Token counting uses whitespace-based splitting (`text.split()`). It is an approximation and not an exact LLM tokenizer measurement.

## Sample Results

| Resume | Format | Characters | Tokens |
|---|---|---:|---:|
| resume_01 | PDF | 356 | 46 |
| resume_02 | PDF | 304 | 39 |
| resume_03 | PDF | 326 | 39 |
| resume_04 | PDF | 314 | 39 |
| resume_05 | TXT | 384 | 47 |
| resume_06 | TXT | 348 | 44 |
| resume_07 | TXT | 318 | 39 |
| resume_08 | TXT | 298 | 37 |

## Error Handling

The application handles:

- Missing resume files.
- Unsupported file formats.
- Empty PDF files.
- PDFs without extractable text, including scanned PDFs without a text layer.

Example:

```text
empty_resume.pdf: Error - No text found.
The PDF may be scanned or the resume file may be empty.
```

## Learning Outcomes

- Document text extraction.
- PDF processing using PyMuPDF.
- Text preprocessing and cleaning.
- File handling and input validation.
- Character and token counting.
- Python modular programming.

## Limitations

- OCR is not implemented for image-based scanned resumes.
- Token counts are approximate whitespace-based counts.
- Header removal currently uses basic common-header matching.

## Author

Kalyana Sundar

## Project Status

Resume input handling implementation completed. 
