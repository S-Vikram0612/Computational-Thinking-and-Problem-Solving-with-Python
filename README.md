# Computational Thinking and Problem Solving with Python

A collection of **83 Python laboratory solutions** for the Computational Thinking and Problem Solving with Python record. The solutions follow the programs in the supplied record and are arranged by exercise topic. Every question file begins with the complete question in a triple-quoted docstring, followed by its Python solution.

## Topics and questions

| Folder | Questions |
| --- | ---: |
| Data Types, Operators and Expressions | 7 |
| Control Statements | 10 |
| Functions and Recursions | 10 |
| Strings | 10 |
| Lists and Tuples | 10 |
| Dictionary | 10 |
| File Handling | 10 |
| NumPy | 5 |
| Pandas | 6 |
| Command Line Arguments and Real-Time Applications | 5 |

Each folder contains `Question1.py`, `Question2.py`, and so on. The Python files contain code only; output examples remain in the laboratory record PDF.

## Requirements

Python 3 is required. The NumPy and Pandas exercises also require the packages listed in [`requirements.txt`](requirements.txt).

Install the packages with:

```bash
python -m pip install -r requirements.txt
```

## Running a solution

Open a question file and run it from a terminal:

```bash
python "Control Statements/Question1.py"
```

Some programs ask for input while running. The first two questions in **Command Line Arguments and Real-Time Applications** expect their values as command-line arguments. For example:

```bash
python "Command Line Arguments and Real-Time Applications/Question1.py" Asha 26131501062 90 82 75
python "Command Line Arguments and Real-Time Applications/Question2.py" Asha Laptop 2500 4
```

File handling exercises may create or read the text files named in their questions. Run those programs from a working directory where the needed input files are available.
