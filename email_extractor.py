
import re
from pathlib import Path

# Get the current project folder
project_folder = Path(__file__).resolve().parent

# Define input and output files
input_file = project_folder / "emails.txt"
output_file = project_folder / "extracted_emails.txt"


def extract_emails():

    try:
        # Read input file
        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()

        # Email pattern
        email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

        # Extract email addresses
        emails = re.findall(email_pattern, text)

        # Remove duplicate email addresses
        emails = list(dict.fromkeys(emails))

        print("\n========== EMAIL EXTRACTOR ==========")

        if emails:
            print("\nEmail addresses found:")

            for email in emails:
                print(email)

            print("\nTotal emails found:", len(emails))

        else:
            print("\nNo email addresses found.")

        # Save output
        with open(output_file, "w", encoding="utf-8") as file:
            for email in emails:
                file.write(email + "\n")

        print("\nResults saved in:", output_file.name)

    except FileNotFoundError:
        print("\nError: emails.txt file not found!")
        print("Please create emails.txt in the Project 3 folder.")

    except OSError as error:
        print("File handling error:", error)


if __name__ == "__main__":
    extract_emails()
