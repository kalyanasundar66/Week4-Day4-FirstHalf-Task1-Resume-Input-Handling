
from pathlib import Path
import tiktoken

from src.resume_reader import read_resume
from src.text_cleaner import clean_resume_text


DATA_FOLDER = Path("data")

# Use the cl100k_base tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text):
    """
    Count tokens using the tiktoken tokenizer.
    """

    return len(encoding.encode(text))


def analyze_resumes():

    print("=" * 65)
    print("                  AI RESUME ANALYZER")
    print("=" * 65)

    resume_files = sorted(
        list(DATA_FOLDER.glob("*.pdf")) +
        list(DATA_FOLDER.glob("*.txt"))
    )

    if not resume_files:
        print("No resume files found in data folder.")
        return

    print("\nRESUME ANALYSIS REPORT")
    print("-" * 65)

    for resume_path in resume_files:

        try:
            extracted_text = read_resume(resume_path)

            cleaned_text = clean_resume_text(
                extracted_text
            )

            character_count = len(cleaned_text)
            token_count = count_tokens(cleaned_text)

            print(
                f"{resume_path.name}: "
                f"{character_count} characters, "
                f"{token_count} tokens"
            )

        except ValueError as error:

            print(
                f"{resume_path.name}: Error - {error}"
            )

        except FileNotFoundError as error:

            print(
                f"{resume_path.name}: Error - {error}"
            )

    print("\n" + "=" * 65)
    print("                 ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    analyze_resumes()
