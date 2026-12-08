# Python Basic Data Analyser

## Overview
This is my first Python project for my portfolio to acquire a contract or full-time remote software engineering position. 

## Goals
- Practice basics of Python, including variables, built-in functions, and small functions.
- Work with lists, for loops, and conditional statements.
- Parse CSV files.
- Build familiarity toget to an engineering measurement analysis tool.

## Requirements
- Python 3

## How to Run
In a terminal/command line in the folder of the practice.py, top-level directory

```bash
python practice.py
```

In a terminal/command line in the top-level directory

```bash
python main.py
```
See flags below or access documentation via help flag
```bash
python main.py --help
python main.py -h
```
#TODO: Update and add all flags
FLAGS:
```
-i, --input

```
#TODO: Add video tutorial/demo
#TODO: Add more extensive help documentation

Running tests: In a terminal/command line in the top-level directory

```bash
python -m pytest -v
```

SQL insertion:
```bash
python -c "from database.database_operations import create_sql_database, insert_measurement_data; create_sql_database(); print(insert_measurement_data([{'timestamp':'2026-12-08 10:00','voltage':180.0,'current':4.6}]))"
```
## Progress
- [X] Complete 15 short Python practice exercises.
- [X] Read data from a CSV file.
- [X] Calculate minimum, maximum, and average values.
- [X] Read timestamped data from CSV.
- [X] Calcuate the power for each voltage and current.
- [X] Calculate the average power.
- [X] Determine and display the highest and lowest input readings.
- [X] Allow for custom file input
- [X] Display a graph of the readings and power in three separate graphs.
- [X] Generate and display a report
- [X] Provide the option to save a report or open an existing report.
- [X] Add test suite.
- [X] Add error handling
- [X] Improve Documentation.
- [ ] TKinter GUI
- [-] Database integration (IN PROG)

## Goals
- Write basic functionality for initial practice of data analysis.
- Demonstrate good coding documentation practices.
- Complete data analyser and generate clear reports
- Tkinter GUI, for easier use
- Connection to database for extensibility
- Robust testing


## Requirements
- Python 3

## Sample Data
1. test_data.csv: Random numbers were used for CSV reading practice
2. basic_current_voltage.csv: Correctly formatted data
3. basic_current_voltage_missing.csv: Correct header but a few missing current or voltage values
4. basic_current_voltage_errors.csv:

## Author
Ebony Arlicia