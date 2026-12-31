# CS50P Final Project — Personal Study Log

## Project overview

Personal Study Log is a small command-line application written in Python. It helps a student keep a record of independent study sessions without needing an online account, a database server, or a paid service. The program asks the user for a subject, the number of minutes studied, and optional notes. It stores each session in a local CSV file so that the information remains available after the program closes. The user can later review all saved sessions or see the total amount of time recorded.

I chose this project because students often study several subjects during a week and can lose track of how much time they have spent on each one. A simple log makes study time visible and encourages consistent habits. The application is intentionally text-based so that it can run in a basic Python environment, including a terminal or a Codespace. It does not require an internet connection and does not send personal study information to a third-party service.

## Features and user experience

When the program starts, it displays a menu with four choices. The first choice adds a study session. The user enters a subject, a whole number of minutes, and optional notes. The program checks that the subject is not blank and that the duration is a positive integer. It also records the date in ISO format (YYYY-MM-DD). If the entered information is invalid, the program explains the problem and returns to the menu instead of crashing.

The second choice displays all saved sessions. Each row shows the date, subject, duration, and notes when notes are present. If the CSV file has not been created yet, the program displays a helpful message rather than trying to open a missing file. The third choice calculates and displays the total number of minutes across all saved sessions. The fourth choice exits the program.

The data is stored in a file named study_log.csv in the directory from which the program is run. The file uses four columns: date, subject, minutes, and notes. Python's csv module handles commas and other characters in notes correctly, which is safer than manually joining values with commas. A header row is written when the file is first created, and later sessions are appended without overwriting existing records.

## Implementation and design

The program is divided into small functions so that data handling can be tested separately from the interactive menu. The add_session function validates the subject, duration, and date before writing a record. It raises ValueError when data is invalid, allowing the menu to display a useful error message. The read_sessions function opens the CSV file and returns its rows as dictionaries. It returns an empty list when no data file exists. The total_minutes function sums the duration column and can work either with a supplied list of sessions or with the saved file. The show_sessions function formats the records for the user and displays the total. The main function controls the menu and connects the other functions.

The application uses only Python's standard library for its main functionality: csv for structured storage, datetime for the current date and date validation, and pathlib for file paths. This keeps installation simple and makes the program portable. Type hints and docstrings make the function interfaces easier to understand. The program also uses UTF-8 text encoding so that notes can contain ordinary international characters.

## Running the program

Use Python 3.10 or later. Open a terminal in this folder and run:

    python project.py

Choose an option from the menu and follow the prompts. The first saved session creates the CSV data file. To run the automated tests, install pytest if it is not already available, then run:

    python -m pytest -q

The tests use temporary directories so they do not alter a user's real study log. They verify that a new file receives a header and a record, that additional sessions append correctly, that invalid values are rejected, that saved records can be read, that totals are calculated, and that the display includes the expected summary.

## Testing and limitations

The project includes unit tests for the core functions. Tests cover normal cases and invalid input, including blank subjects, zero or negative durations, and dates that do not follow the required format. The tests also check that multiple sessions are preserved and that the displayed total matches the stored records. The tests are designed to be repeatable and do not depend on the current date because test cases can supply a fixed date.

This is a local learning application. It does not currently provide charts, editing or deleting existing sessions, subject-specific reports, or automatic backups. If the CSV file is manually changed into an invalid format, the program may need the file to be repaired before it can read every record. These are reasonable limitations for a small first version and possible directions for future improvements.

## CS50P project status

The Python implementation, README, and unit tests are included in this repository. Local tests should be run before submission. The required project video still needs to be recorded, and the official CS50P project requirements should be reviewed before submitting. A GitHub commit and passing local tests do not constitute an official CS50P submission.


Official project requirements: https://cs50.harvard.edu/python/project/
