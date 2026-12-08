# CodeAlpha Email Extractor

## Project Description
The Email Extractor is a Python-based automation project that extracts email addresses from a text file and saves them into a separate output file.

This project is developed as Task 3 of the CodeAlpha Python Programming Virtual Internship.

## Features
- Reads text from a TXT file.
- Extracts email addresses using Regular Expressions.
- Removes duplicate email addresses.
- Saves extracted email addresses into a separate text file.
- Displays the total number of emails found.
- Handles missing input files and file-related errors.

## Technologies Used
- Python
- Regular Expressions (`re` module)
- File Handling
- `pathlib` module
- Exception Handling

## Project Structure

```text
Project 3/
│
├── email_extractor.py
├── emails.txt
├── extracted_emails.txt
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Make sure `emails.txt` is present in the project folder.
4. Open the VS Code terminal.
5. Run the following command:

```bash
python email_extractor.py
```

## Input File

The program reads text and email addresses from `emails.txt`.

## Output File

The extracted email addresses are automatically saved in:

`extracted_emails.txt`

## Learning Outcomes

Through this project, I learned:
- How to use Regular Expressions.
- How to read and write text files using Python.
- How to extract specific patterns from text.
- How to handle file-related errors.
- How to automate repetitive tasks using Python.

## Internship

**Internship Provider:** CodeAlpha  
**Domain:** Python Programming  
**Project:** Task 3 – Task Automation with Python Scripts