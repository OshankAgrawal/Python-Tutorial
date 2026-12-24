<div align="center">

<!-- Neumorphism Python Basics Pipeline SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="250" viewBox="0 0 900 250" role="img" aria-label="Python Basics Pipeline Diagram">
  <defs>
    <filter id="neu-out" x="-15%" y="-15%" width="140%" height="140%">
      <feDropShadow dx="-5" dy="-5" stdDeviation="6" flood-color="#ffffff" flood-opacity="0.9"/>
      <feDropShadow dx="5" dy="5" stdDeviation="6" flood-color="#a3b1c6" flood-opacity="0.62"/>
    </filter>
    <filter id="neu-sm" x="-20%" y="-20%" width="150%" height="150%">
      <feDropShadow dx="-3" dy="-3" stdDeviation="4" flood-color="#ffffff" flood-opacity="0.92"/>
      <feDropShadow dx="3" dy="3" stdDeviation="4" flood-color="#a3b1c6" flood-opacity="0.58"/>
    </filter>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e7ecf3"/>
      <stop offset="100%" stop-color="#d8dfe9"/>
    </linearGradient>
  </defs>

  <rect width="900" height="250" rx="26" fill="url(#bg)"/>

  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">00 · Python Basics</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Core building blocks of every Python program</text>
    <rect x="742" y="30" width="116" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="800" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#3776ab">6 Notebooks</text>

    <!-- Connecting track -->
    <line x1="120" y1="150" x2="780" y2="150" stroke="#b9c5d6" stroke-width="4" stroke-linecap="round"/>

    <!-- Card 1 -->
    <rect x="42" y="100" width="142" height="100" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="60" y="114" width="38" height="20" rx="10" fill="#3776ab"/>
    <text x="79" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">00</text>
    <text x="60" y="156" font-size="14" font-weight="700" fill="#2d3748">Syntax</text>
    <text x="60" y="176" font-size="11" fill="#5b6b82">print · comments</text>
    <text x="60" y="191" font-size="11" fill="#5b6b82">indentation</text>

    <!-- Card 2 -->
    <rect x="210" y="100" width="142" height="100" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="228" y="114" width="38" height="20" rx="10" fill="#0d9488"/>
    <text x="247" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">01–02</text>
    <text x="228" y="156" font-size="14" font-weight="700" fill="#2d3748">Data &amp; Vars</text>
    <text x="228" y="176" font-size="11" fill="#5b6b82">int · float · str</text>
    <text x="228" y="191" font-size="11" fill="#5b6b82">bool · assign</text>

    <!-- Card 3 -->
    <rect x="378" y="100" width="142" height="100" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="396" y="114" width="38" height="20" rx="10" fill="#6366f1"/>
    <text x="415" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">03</text>
    <text x="396" y="156" font-size="14" font-weight="700" fill="#2d3748">Input</text>
    <text x="396" y="176" font-size="11" fill="#5b6b82">input()</text>
    <text x="396" y="191" font-size="11" fill="#5b6b82">user strings</text>

    <!-- Card 4 -->
    <rect x="546" y="100" width="142" height="100" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="564" y="114" width="38" height="20" rx="10" fill="#d97706"/>
    <text x="583" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">04</text>
    <text x="564" y="156" font-size="14" font-weight="700" fill="#2d3748">Operators</text>
    <text x="564" y="176" font-size="11" fill="#5b6b82">+ - * / · == !=</text>
    <text x="564" y="191" font-size="11" fill="#5b6b82">and · or · not</text>

    <!-- Card 5 -->
    <rect x="714" y="100" width="144" height="100" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="732" y="114" width="38" height="20" rx="10" fill="#10b981"/>
    <text x="751" y="128" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">05</text>
    <text x="732" y="156" font-size="14" font-weight="700" fill="#2d3748">Type Casting</text>
    <text x="732" y="176" font-size="11" fill="#5b6b82">int() · float()</text>
    <text x="732" y="191" font-size="11" fill="#5b6b82">str() · bool()</text>
  </g>
</svg>

</div>

# Python Basics

Learn the fundamental syntax and concepts used throughout Python.

## Notebooks

| Notebook | Topic |
|---|---|
| [00-Basic-python.ipynb](./00-Basic-python.ipynb) | Python syntax, indentation, comments, `print()`, and keywords |
| [01-variables.ipynb](./01-variables.ipynb) | Declaring, assigning, and naming variables |
| [02-DataTypes.ipynb](./02-DataTypes.ipynb) | Built-in data types (`int`, `float`, `str`, `bool`, and more) |
| [03-Input-function.ipynb](./03-Input-function.ipynb) | Reading user input with `input()` |
| [04-Operators.ipynb](./04-Operators.ipynb) | Arithmetic, assignment, comparison, logical operators, and precedence |
| [05-Type-Casting.ipynb](./05-Type-Casting.ipynb) | Converting values with `int()`, `float()`, `str()`, and `bool()` |

## Suggested Workflow

1. Open each notebook in Jupyter or VS Code.
2. Run every example in sequence.
3. Change variables and inputs to observe the result.
4. Try creating your own examples for each concept.

## Practice

- [Basics Assignment](../Assignments/01-Basics-Assignment.ipynb)
- [Basics Exercise 1](../Exercise/01-Basics.ipynb)
- [Basics Exercise 2](../Exercise/02-Basics.ipynb)
