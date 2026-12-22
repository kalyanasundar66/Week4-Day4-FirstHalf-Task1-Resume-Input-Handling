
from pathlib import Path

from src.resume_reader import read_resume
from src.text_cleaner import clean_resume_text


# Resume dataset folder
DATA_FOLDER = Path("data")


def count_tokens(text):
    """
    Count tokens using whitespace-based splitting.

    This is a simple approximate token count,
    not an exact LLM tokenizer count.
    """
    return len(text.split())


def analyze_resumes():

    print("=" * 60)
    print("             AI RESUME ANALYZER")
    print("              RESUME REPORT")
    print("=" * 60)

    # Find all PDF and TXT resume files
    resume_files = sorted(
        list(DATA_FOLDER.glob("*.pdf")) +
        list(DATA_FOLDER.glob("*.txt"))
    )

    if not resume_files:
        print("No resume files found in data folder.")
        return

    # Process each resume
    for resume_path in resume_files:

        try:
            # Extract resume text
            extracted_text = read_resume(resume_path)

            # Clean extracted text
            cleaned_text = clean_resume_text(extracted_text)

            # Calculate statistics
            character_count = len(cleaned_text)
            token_count = count_tokens(cleaned_text)

            print(f"\nResume: {resume_path.name}")
            print(f"Characters: {character_count}")
            print(f"Tokens: {token_count}")

        except Exception as error:

            print(f"\n{resume_path.name}: Error - {error}")

    print("\n" + "=" * 60)
    print("             ANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    analyze_resumes()
