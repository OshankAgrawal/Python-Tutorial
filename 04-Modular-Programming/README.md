<div align="center">

<!-- Neumorphism Standard Library Hub SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270" role="img" aria-label="Modular Programming Standard Library Hub">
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
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">04 · Modular Programming</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Import built-in standard library modules to build faster</text>
    <rect x="742" y="30" width="116" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="800" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#3776ab">4 Modules</text>

    <!-- Connector Lines -->
    <line x1="250" y1="128" x2="365" y2="164" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="250" y1="208" x2="365" y2="174" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="650" y1="128" x2="535" y2="164" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="650" y1="208" x2="535" y2="174" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <!-- Central Hub -->
    <rect x="358" y="128" width="184" height="80" rx="24" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="450" y="162" text-anchor="middle" font-size="16" font-weight="700" fill="#2d3748">import module</text>
    <text x="450" y="184" text-anchor="middle" font-size="11.5" fill="#5b6b82">Python Standard Library</text>

    <!-- Left Top: datetime -->
    <rect x="42" y="96" width="212" height="62" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="72" cy="127" r="10" fill="#3776ab"/>
    <text x="92" y="123" font-size="14" font-weight="700" fill="#2d3748">datetime</text>
    <text x="92" y="142" font-size="11" fill="#5b6b82">20 · Dates, times &amp; deltas</text>

    <!-- Left Bottom: math -->
    <rect x="42" y="176" width="212" height="62" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="72" cy="207" r="10" fill="#0d9488"/>
    <text x="92" y="203" font-size="14" font-weight="700" fill="#2d3748">math</text>
    <text x="92" y="222" font-size="11" fill="#5b6b82">21 · Constants &amp; functions</text>

    <!-- Right Top: random -->
    <rect x="646" y="96" width="212" height="62" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="676" cy="127" r="10" fill="#d97706"/>
    <text x="696" y="123" font-size="14" font-weight="700" fill="#2d3748">random</text>
    <text x="696" y="142" font-size="11" fill="#5b6b82">22 · Numbers &amp; shuffling</text>

    <!-- Right Bottom: os -->
    <rect x="646" y="176" width="212" height="62" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="676" cy="207" r="10" fill="#6366f1"/>
    <text x="696" y="203" font-size="14" font-weight="700" fill="#2d3748">os</text>
    <text x="696" y="222" font-size="11" fill="#5b6b82">23 · Files &amp; directories</text>
  </g>
</svg>

</div>

# Modular Programming

Use Python's standard library to work with dates, mathematical operations, random values, and operating-system resources.

## Notebooks

| Notebook | Module |
|---|---|
| [20-Datetime-Module.ipynb](./20-Datetime-Module.ipynb) | `datetime` — dates, times, formatting, and `datetime` objects |
| [21-Math-Module.ipynb](./21-Math-Module.ipynb) | `math` — constants, powers, roots, rounding, and math helpers |
| [22-Random-Module.ipynb](./22-Random-Module.ipynb) | `random` — random numbers, choices, and shuffling |
| [23-OS-Module.ipynb](./23-OS-Module.ipynb) | `os` — paths, directories, and filesystem operations |

> Run `os` examples carefully in a test directory. Some examples may create, rename, or remove files.

## Practice

- [Modules and Packages Assignment](../Assignments/08-Modules-and-Packages-Assignment.ipynb)
- [Datetime Module Exercise](../Exercise/13-datetime-Module.ipynb)
- [Math Module Exercise](../Exercise/14-math-Module.ipynb)
- [Random Module Exercise](../Exercise/15-random-Module.ipynb)
- [OS Module Exercise](../Exercise/16-os-Module.ipynb)
