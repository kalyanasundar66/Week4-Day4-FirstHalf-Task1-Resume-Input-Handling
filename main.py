
from pathlib import Path
import tiktoken

from src.resume_reader import read_resume
from src.text_cleaner import clean_resume_text


# Resume dataset folder
DATA_FOLDER = Path("data")

# Initialize tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


def count_tokens(text):
    """
    Count tokens using the tiktoken tokenizer.
    """

    return len(encoding.encode(text))


def analyze_resumes():
    """
    Extract, clean and analyze all PDF and TXT resumes.
    """

    print("=" * 65)
    print("                  AI RESUME ANALYZER")
    print("=" * 65)

    print("\nRESUME ANALYSIS REPORT")
    print("-" * 65)

    # Check whether the data folder exists
    if not DATA_FOLDER.exists():

        print("Error: Data folder not found.")
        return

    # Find all PDF and TXT resume files
    resume_files = sorted(
        list(DATA_FOLDER.glob("*.pdf")) +
        list(DATA_FOLDER.glob("*.txt"))
    )

    # Check whether resume files are available
    if not resume_files:

        print("No resume files found in data folder.")
        return

    successful_resumes = 0
    failed_resumes = 0

    total_characters = 0
    total_tokens = 0

    # Process each resume
    for resume_path in resume_files:

        try:

            # Extract resume text
            extracted_text = read_resume(resume_path)

            # Clean extracted text
            cleaned_text = clean_resume_text(
                extracted_text
            )

            # Check cleaned content
            if not cleaned_text.strip():

                raise ValueError(
                    "No readable text available after cleaning."
                )

            # Calculate character count
            character_count = len(cleaned_text)

            # Calculate token count
            token_count = count_tokens(cleaned_text)

            # Display individual resume results
            print(
                f"{resume_path.name}: "
                f"{character_count} characters, "
                f"{token_count} tokens"
            )

            # Update successful processing statistics
            successful_resumes += 1
            total_characters += character_count
            total_tokens += token_count

        except FileNotFoundError as error:

            print(
                f"{resume_path.name}: Error - {error}"
            )

            failed_resumes += 1

        except ValueError as error:

            print(
                f"{resume_path.name}: Error - {error}"
            )

            failed_resumes += 1

        except Exception as error:

            print(
                f"{resume_path.name}: "
                f"Unexpected error - {error}"
            )

            failed_resumes += 1

    # Display final summary
    print("\n" + "=" * 65)
    print("                  ANALYSIS SUMMARY")
    print("=" * 65)

    print(f"Total files processed: {len(resume_files)}")
    print(f"Successful resumes: {successful_resumes}")
    print(f"Failed resumes: {failed_resumes}")

    print("-" * 65)

    print(f"Total characters: {total_characters}")
    print(f"Total tokens: {total_tokens}")

    print("=" * 65)
    print("                 ANALYSIS COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    analyze_resumes()
