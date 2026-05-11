# Python Programming Practice 7 and 8

This project is for:

- Python Programming Practice 7 - Week 7: Advanced OOP
- Python Programming Practice 8 - Week 8: Modules, Packages, and Unit Tests

My variant is Variant A because the last digit of my ID is 3.

Variant A uses:

```python
GpaAnalyser(DataAnalyser)
```

## Project Structure

```text
project/
├── main.py
├── students.csv
├── README.md
├── analytics/
│   ├── __init__.py
│   ├── file_manager.py
│   ├── data_loader.py
│   ├── analyser.py
│   ├── result_saver.py
│   └── report.py
└── tests/
    ├── __init__.py
    └── test_analyser.py
```

## How to Run

Run the main program from the project folder:

```bash
python main.py
```

Run the tests from the project folder:

```bash
python -m unittest tests/test_analyser.py -v
```

## Practice 7 Concepts

Inheritance is used when `GpaAnalyser` and `CountryAnalyser` inherit from `DataAnalyser`.

Method overriding is used when child classes have their own `analyse`, `print_results`, and `__str__` methods.

Association is shown in the `Report` class. It uses an analyser object and a saver object.

Polymorphism is shown in `main.py`, where different analyser objects are stored in one list and the same methods are called in a loop.

## Practice 8 Concepts

Modules are used because classes are split into separate `.py` files.

Package is used because these modules are placed inside the `analytics` folder with `__init__.py`.

Unit tests are used in `tests/test_analyser.py` with the `unittest` module.

## Classes

`FileManager` checks if the CSV file exists and creates the output folder.

`DataLoader` loads data from `students.csv` and prints the first 5 rows.

`DataAnalyser` is the base class for all analyser classes.

`GpaAnalyser` analyses GPA statistics for Variant A.

`CountryAnalyser` counts students by country and shows the top 3 countries.

`ResultSaver` saves analysis results to a JSON file.

`Report` generates a report by using an analyser and a saver.

## What GpaAnalyser Counts

`GpaAnalyser` reads the `GPA` field and calculates:

- total number of students
- average GPA
- highest GPA
- lowest GPA
- number of students with GPA greater than 3.5
