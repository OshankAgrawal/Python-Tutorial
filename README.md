<p align="center">
  <img src="./assets/python-tutorial-roadmap.svg" alt="Python Tutorial Neumorphism Learning Roadmap" width="100%" />
</p>

# Python Tutorial

A beginner-friendly collection of Python tutorials, exercises, assignments, and mini projects. The material starts with Python basics and progresses through control flow, data structures, functions, standard modules, file handling, exception handling, and object-oriented programming.

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Theme](https://img.shields.io/badge/Theme-Neumorphism-5b6b82?style=flat-square)](#)
[![Level](https://img.shields.io/badge/Level-Beginner-10b981?style=flat-square)](#learning-path)
[![License](https://img.shields.io/badge/License-MIT-d97706?style=flat-square)](./LICENSE)

## Table of Contents

- [What You Will Learn](#what-you-will-learn)
- [Learning Path](#learning-path)
- [Tutorial Modules](#tutorial-modules)
- [Assignments and Exercises](#assignments-and-exercises)
- [Mini Projects](#mini-projects)
- [Extra Resources](#extra-resources)
- [Getting Started](#getting-started)
- [Running the Material](#running-the-material)
- [Repository Structure](#repository-structure)
- [Study Tips](#study-tips)
- [Contributing](#contributing)
- [License](#license)

## What You Will Learn

- Variables, data types, input/output, operators, and type casting
- Conditional statements, loops, and transfer statements
- Strings and collection data structures (`list`, `tuple`, `set`, `dict`)
- Functions, recursion, `map()`, `filter()`, and `lambda` functions
- Standard library modules: `datetime`, `math`, `random`, and `os`
- File handling and safe context managers
- Exception handling with `try`, `except`, `else`, `finally`, and `raise`
- Object-oriented programming: classes, objects, encapsulation, abstraction, inheritance, and polymorphism

## Learning Path

Work through the repository in this recommended order:

1. **00 — Python Basics**
2. **01 — Control Flow Statements**
3. **02 — Data Structures**
4. **03 — Functions**
5. **04 — Modular Programming**
6. **05 — File Handling**
7. **06 — Exception Handling**
8. **07 — Object-Oriented Programming**
9. **Assignments & Exercises**
10. **Mini Projects**

## Tutorial Modules

| Module | Notebooks / Files | Topics |
|---|---|---|
| [00-Python-Basics](./00-Python-Basics/) | 6 notebooks (`00`–`05`) | Syntax, variables, data types, input, operators, and type casting |
| [01-Control-Flow-Statements](./01-Control-Flow-Statements/) | 3 notebooks (`06`–`08`) | Conditional statements, loops, and transfer statements |
| [02-Data-Structures](./02-Data-Structures/) | 6 notebooks (`09`–`14`) | Strings, lists, list examples, tuples, sets, and dictionaries |
| [03-Functions](./03-Functions/) | 5 notebooks (`15`–`19`) | Functions, examples, recursion, `map()`/`filter()`, and `lambda` |
| [04-Modular-Programming](./04-Modular-Programming/) | 4 notebooks (`20`–`23`) | `datetime`, `math`, `random`, and `os` modules |
| [05-File-Handling](./05-File-Handling/) | 1 notebook (`24`) + 4 sample `.txt` files | Reading, writing, appending, and managing text files |
| [06-Exception-Handling](./06-Exception-Handling/) | 1 notebook (`25`) | Detecting and handling runtime errors |
| [07-OOPs](./07-OOPs/) | 5 notebooks + 4 `.py` files + SVG | Introduction, encapsulation, abstraction, inheritance, polymorphism |

## Assignments and Exercises

- [Assignments](./Assignments/) — **10 topic-based assignment notebooks** covering basics through exception handling.
- [Exercise](./Exercise/) — **18 practice notebooks** (`01`–`17`, including `08-Lists` and `08-Lists-2`) covering syntax, control flow, patterns, strings, data structures, functions, modules, and exception handling.

Use the tutorial notebooks to learn a concept, then complete the related assignment or exercise before reviewing examples.

## Mini Projects

| Project | Concepts Practiced | Status |
|---|---|---|
| [Email Validator](./Projects/01-Email-validator/) | String operations, `@` count, and domain validation | Brief ready (`python_code.py` template) |
| [Phone Number Validator](./Projects/02-phone-number-validator/) | Calling codes, digit and length checks | Brief ready (`python_code.py` template) |
| [Password Validator](./Projects/03-password-validator/) | Length and character-class validation rules | Brief ready (`python_code.py` template) |
| [Number Guessing Game](./Projects/04-Number-Guessing-Game/) | Random numbers, loops, hints, and attempt tracking | Brief ready (`python_code.py` template) |
| [Basic ATM System](./Projects/05-Basic-ATM-System/) | Menus, PIN auth, deposits, withdrawals, PIN change | Brief ready (`python_code.py` template) |
| [Voting System](./Projects/06-Voting-System/) | Lists, counters, validation, percentages, ties | Brief ready (`python_code.py` template) |

Each project folder includes a detailed brief (`detailed_description.md` or `detailed-description.md`), a starter `python_code.py`, and an `output.md` file ready for sample output.

> The ATM and voting examples are educational simulations. They are not production-ready security or election systems.

## Extra Resources

- [100 Python Practice Problems.pdf](./100%20Python%20Practice%20Problems.pdf) — Additional practice problem set.
- [text.txt](./text.txt) — Sample text file at the repository root.

## Getting Started

### Prerequisites

- Python 3
- Jupyter Notebook, JupyterLab, or VS Code with Python & Jupyter extensions
- Git

### Clone the Repository

```bash
git clone https://github.com/OshankAgrawal/Python-Tutorial.git
cd Python-Tutorial
```

### Create a Virtual Environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Jupyter

```bash
python -m pip install --upgrade pip
python -m pip install jupyter
```

## Running the Material

### Open a Notebook

```bash
jupyter notebook
```

Open [00-Python-Basics/00-Basic-python.ipynb](./00-Python-Basics/00-Basic-python.ipynb) and run cells in order with **Shift+Enter**.

### Run a Project

After implementing a project's `python_code.py`:

```bash
python Projects/04-Number-Guessing-Game/python_code.py
```

On macOS/Linux, use `python3` if needed.

## Repository Structure

```text
Python-Tutorial/
├── 00-Python-Basics/
├── 01-Control-Flow-Statements/
├── 02-Data-Structures/
├── 03-Functions/
├── 04-Modular-Programming/
├── 05-File-Handling/
├── 06-Exception-Handling/
├── 07-OOPs/
├── Assignments/
├── Exercise/
├── Projects/
├── 100 Python Practice Problems.pdf
├── text.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Study Tips

- Run every example rather than only reading it.
- Predict the output before executing a cell.
- Change values and observe how behavior changes.
- Recreate examples without looking at the solution.
- Complete assignments before checking or writing project implementations.
- Add your own test cases for edge cases and invalid input.

## Contributing

Contributions are welcome. You can:

- Fix errors in notebooks or Python files
- Improve explanations and examples
- Add exercises or test cases
- Implement or enhance project starter files and sample outputs
- Correct spelling or formatting

```bash
git checkout -b improve-python-tutorial
# Make and test your changes
git add .
git commit -m "Improve Python tutorial content"
git push origin improve-python-tutorial
```

Then open a pull request on GitHub.

## License

This repository is licensed under the [MIT License](./LICENSE).
