<div align="center">

<!-- Neumorphism Control Flow Diagram SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270" role="img" aria-label="Control Flow Statements Diagram">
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

  <rect width="900" height="270" rx="26" fill="url(#bg)"/>

  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">01 · Control Flow Statements</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Branching decisions, repeated execution, and loop control</text>
    <rect x="742" y="30" width="116" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="800" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0d9488">3 Notebooks</text>

    <!-- Branching Card -->
    <rect x="42" y="96" width="260" height="142" rx="20" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="64" y="114" width="60" height="22" rx="11" fill="#3776ab"/>
    <text x="94" y="129" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">06</text>
    <text x="136" y="130" font-size="15" font-weight="700" fill="#2d3748">Conditionals</text>
    <rect x="64" y="150" width="216" height="26" rx="10" fill="#dce2ea"/>
    <text x="172" y="167" text-anchor="middle" font-size="12" font-weight="600" fill="#2d3748">if  condition  →  branch A</text>
    <rect x="64" y="184" width="102" height="32" rx="12" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="115" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#0d9488">elif</text>
    <rect x="178" y="184" width="102" height="32" rx="12" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="229" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#6366f1">else</text>

    <!-- Arrows -->
    <path d="M308 167 L322 167" stroke="#b9c5d6" stroke-width="3" stroke-linecap="round"/>

    <!-- Loops Card -->
    <rect x="326" y="96" width="260" height="142" rx="20" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="348" y="114" width="60" height="22" rx="11" fill="#0d9488"/>
    <text x="378" y="129" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">07</text>
    <text x="420" y="130" font-size="15" font-weight="700" fill="#2d3748">Loops</text>
    <rect x="348" y="150" width="216" height="26" rx="10" fill="#dce2ea"/>
    <text x="456" y="167" text-anchor="middle" font-size="12" font-weight="600" fill="#2d3748">range() · Nested Loops</text>
    <rect x="348" y="184" width="102" height="32" rx="12" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="399" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#3776ab">for loop</text>
    <rect x="462" y="184" width="102" height="32" rx="12" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="513" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706">while loop</text>

    <!-- Arrows -->
    <path d="M592 167 L606 167" stroke="#b9c5d6" stroke-width="3" stroke-linecap="round"/>

    <!-- Transfer Card -->
    <rect x="610" y="96" width="248" height="142" rx="20" fill="#e0e5ec" filter="url(#neu-out)"/>
    <rect x="632" y="114" width="60" height="22" rx="11" fill="#6366f1"/>
    <text x="662" y="129" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">08</text>
    <text x="704" y="130" font-size="15" font-weight="700" fill="#2d3748">Transfer</text>
    <rect x="632" y="150" width="204" height="22" rx="11" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="734" y="165" text-anchor="middle" font-size="11.5" font-weight="700" fill="#e11d48">break → exit loop</text>
    <rect x="632" y="178" width="204" height="22" rx="11" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="734" y="193" text-anchor="middle" font-size="11.5" font-weight="700" fill="#d97706">continue → skip iteration</text>
    <rect x="632" y="206" width="204" height="22" rx="11" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="734" y="221" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b6b82">pass → do nothing</text>
  </g>
</svg>

</div>

# Control Flow Statements

Practice choosing which statements run and repeating actions with loops.

## Notebooks

| Notebook | Topic |
|---|---|
| [06-Conditional-Statements.ipynb](./06-Conditional-Statements.ipynb) | `if`, `if-else`, `if-elif-else`, and nested conditionals |
| [07-Loops.ipynb](./07-Loops.ipynb) | `range()`, `for` loops, `while` loops, and nested loops |
| [08-Transfer-Statements.ipynb](./08-Transfer-Statements.ipynb) | `break`, `continue`, and `pass` |

## Practice Tip

Before running a loop, calculate the first few iterations by hand. Verify the result by comparing it with the notebook output.

## Practice

- [Control Flow Assignment](../Assignments/02-Control-Flow-statements-Assignment.ipynb)
- [If/Else Exercise](../Exercise/03-if-else-statements.ipynb)
- [Loops Exercise](../Exercise/04-loops.ipynb)
- [Conditional Statements Exercise](../Exercise/05-conditional-statements.ipynb)
- [Patterns Exercise](../Exercise/07-Patterns.ipynb)
