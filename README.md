# Python Tutorial

A beginner-friendly collection of Python tutorials, exercises, assignments, and mini projects. The material starts with Python basics and progresses through control flow, data structures, functions, modules, file handling, exception handling, and object-oriented programming.

[![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Level](https://img.shields.io/badge/Level-Beginner-green)](#learning-path)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

## Table of Contents

- [What You Will Learn](#what-you-will-learn)
- [Learning Path](#learning-path)
- [Tutorial Modules](#tutorial-modules)
- [Assignments and Exercises](#assignments-and-exercises)
- [Mini Projects](#mini-projects)
- [Getting Started](#getting-started)
- [Running the Material](#running-the-material)
- [Repository Structure](#repository-structure)
- [Contributing](#contributing)
- [License](#license)

## What You Will Learn

- Variables, input/output, operators, and type casting
- Conditional statements and loops
- Strings and collection data structures
- Functions, recursion, `map()`, `filter()`, and lambda functions
- Standard modules such as `datetime`, `math`, `random`, and `os`
- File handling and exception handling
- Classes, objects, and basic object-oriented programming

## Learning Path

For a structured learning experience, work through the repository in this order:

1. Python basics
2. Control-flow statements
3. Data structures
4. Functions
5. Standard modules
6. File handling
7. Exception handling
8. Object-oriented programming
9. Assignments and exercises
10. Mini projects

## Tutorial Modules

| Module | Topics |
|---|---|
| [00-Python-Basics](./00-Python-Basics/) | Variables, data types, input, operators, and type casting |
| [01-Control-Flow-Statements](./01-Control-Flow-Statements/) | Conditional statements, loops, and transfer statements |
| [02-Data-Structures](./02-Data-Structures/) | Strings, lists, tuples, sets, and dictionaries |
| [03-Functions](./03-Functions/) | Functions, recursion, `map()`, `filter()`, and lambda functions |
| [04-Modular-Programming](./04-Modular-Programming/) | `datetime`, `math`, `random`, and `os` modules |
| [05-File-Handling](./05-File-Handling/) | Reading, writing, and managing files |
| [06-Exception-Handling](./06-Exception-Handling/) | Detecting and handling runtime errors |
| [07-OOPs](./07-OOPs/) | Python classes, objects, and basic OOP concepts |

## Assignments and Exercises

The [Assignments](./Assignments/) directory contains topic-based practice notebooks for the core Python concepts.

The [Exercise](./Exercise/) directory contains additional notebooks covering basic syntax, control flow, patterns, data structures, functions, and standard modules.

Use the tutorial notebooks to learn a concept, then complete the related assignment or exercise without copying the examples.

## Mini Projects

| Project | Concepts Practiced |
|---|---|
| [Email Validator](./Projects/01-Email-validator/) | String operations and input validation |
| [Phone Number Validator](./Projects/02-phone-number-validator/) | Character and format validation |
| [Password Validator](./Projects/03-password-validator/) | Conditions and password rules |
| [Number Guessing Game](./Projects/04-Number-Guessing-Game/) | Random numbers, loops, and comparisons |
| [Basic ATM System](./Projects/05-Basic-ATM-System/) | Menus, PIN checks, and transactions |
| [Voting System](./Projects/06-Voting-System/) | Lists, counters, validation, and result calculation |

Each project folder includes a problem description, a Python implementation, and sample or expected output.

> The ATM and voting examples are educational simulations. They are not production-ready security or election systems.

## Getting Started

### Prerequisites

- Python 3
- Jupyter Notebook or JupyterLab
- Git

### Clone the Repository

```bash
git clone https://github.com/OshankAgrawal/Python-Tutorial.git
cd Python-Tutorial
```

### Create a Virtual Environment

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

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

Start Jupyter from the repository root:

```bash
jupyter notebook
```

Open [00-Python-Basics/00-Basic-python.ipynb](./00-Python-Basics/00-Basic-python.ipynb), then run cells in order with **Shift+Enter**.

You can also open and run notebook files directly in VS Code with the Python and Jupyter extensions.

### Run a Project

From the repository root:

```bash
python Projects/04-Number-Guessing-Game/python_code.py
```

On macOS/Linux, use `python3` if that is the Python command available on your system.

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
├── .gitignore
└── README.md
```

## Study Tips

- Run every example rather than only reading it.
- Predict the output before executing a cell.
- Change values and observe how the behavior changes.
- Recreate examples without looking at the solution.
- Complete assignments before checking project implementations.
- Add your own test cases for edge cases and invalid input.

## Contributing

Contributions are welcome. You can:

- Fix errors in notebooks or Python files
- Improve explanations and examples
- Add exercises or test cases
- Improve project descriptions and output samples
- Correct spelling or formatting

To contribute:

```bash
git checkout -b improve-python-tutorial
# Make and test your changes
git add .
git commit -m "Improve Python tutorial content"
git push origin improve-python-tutorial
```

Then open a pull request on GitHub. Please keep examples clear, focused, and beginner-friendly.

## License

This repository is licensed under the [MIT License](./LICENSE).
