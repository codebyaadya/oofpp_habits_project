# HabiTrack – Habit Tracking Application

HabiTrack is a simple, backend-only habit tracking application developed using Python. It allows users to create and manage daily and weekly habits, record their completions, and monitor their progress over time.

The application was developed as part of the IU International University of Applied Sciences portfolio task for the course **Object Oriented and Functional Programming with Python (DLBDSOOFPP01)**.

## Features

- **Habit management:** Create, complete, list and delete habits.
- **Daily and weekly habits:** Track habits based on two different periodicities.
- **Progress tracking:** Record habit completions and calculate current and longest streaks.
- **SQLite database:** Store habits and their completion history between sessions.
- **Analytics:** Analyse habit progress and identify completion patterns.
- **Predefined habits:** Includes sample habits and completion data for testing and demonstration.
- **Automated testing:** Includes separate test files for habit logic, database operations and analytics.

## Technologies Used

- **Python:** Main programming language.
- **SQLite:** Database for storing habits and completion records.
- **Click:** Command-line interface framework.
- **Functools:** Supports functional programming operations.
- **Pytest:** Used for automated testing.

## Requirements

- Python 3.7 or later
- Click
- Pytest (for running the tests)

All external dependencies are listed in `requirements.txt`.

## Installation

Clone the repository:

```bash
git clone https://github.com/codebyaadya/oofpp_habits_project.git
```

Navigate to the project directory:

```bash
cd oofpp_habits_project
```

Create a virtual environment (recommended):

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Mac/Linux:**
```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Getting Started

To load the predefined habits and their sample completion data, run:

```bash
python main.py seed
```

To display the available habits, run:

```bash
python main.py list
```

## Using HabiTrack

The application provides commands for managing habits and analysing progress.

Examples:

**Create a habit:**
```bash
python main.py create
```

**Complete a habit:**
```bash
python main.py complete "Read 30 minutes"
```

**Delete a habit:**
```bash
python main.py delete "Read 30 minutes"
```

**View analytics:**
```bash
python main.py analyse list                              # all tracked habits
python main.py analyse daily                             # all daily habits
python main.py analyse weekly                            # all weekly habits
python main.py analyse longest                           # longest streak of all habits
python main.py analyse habit --name "Read 30 minutes"    # longest streak of one habit
python main.py analyse struggled                         # habits ranked by missed periods
```

Running `python main.py` without a command opens an interactive menu.

## Project Structure

The project is organised into separate Python modules to keep the application easy to understand and maintain.

```text
HabiTrack/
│
├── habit_tracker/
│   ├── __init__.py
│   ├── analytics.py
│   ├── database.py
│   ├── fixtures.py
│   └── habit.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_analytics.py
│   ├── test_database.py
│   └── test_habit.py
│
├── .gitignore
├── README.md
├── main.py
└── requirements.txt
```

### Main Modules

- **main.py:** Entry point of the application and command-line interaction.
- **habit_tracker/habit.py:** Contains the Habit class and the logic for recording completions and calculating streaks.
- **habit_tracker/database.py:** Handles database operations using SQLite.
- **habit_tracker/analytics.py:** Contains functions for analysing habit data.
- **habit_tracker/fixtures.py:** Provides predefined habits and sample completion data.
- **tests/:** Contains automated tests (shared fixtures in `conftest.py`) for the main application components.

## Running the Tests

The application uses Pytest for automated testing.

To run the test suite, use:

```bash
python -m pytest
```

The tests cover habit functionality, database operations and analytics calculations.

## Conclusion

HabiTrack demonstrates the use of object-oriented and functional programming concepts in Python. By combining habit management, database storage and progress analytics, the application provides a simple way to organise daily and weekly activities while monitoring personal progress.

## Future Improvements

Possible improvements include adding more habit scheduling options, expanding the analytics features and developing a graphical user interface.
