<div align="center">

<!-- Neumorphism Phone Number Validator Pipeline SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="210" viewBox="0 0 880 210" role="img" aria-label="Phone Number Validation Pipeline Diagram">
  <defs>
    <filter id="neu-out" x="-15%" y="-15%" width="140%" height="140%">
      <feDropShadow dx="-5" dy="-5" stdDeviation="6" flood-color="#ffffff" flood-opacity="0.9"/>
      <feDropShadow dx="5" dy="5" stdDeviation="6" flood-color="#a3b1c6" flood-opacity="0.62"/>
    </filter>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e7ecf3"/>
      <stop offset="100%" stop-color="#d8dfe9"/>
    </linearGradient>
  </defs>

  <rect width="880" height="210" rx="24" fill="url(#bg)"/>
  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="40" y="44" font-size="20" font-weight="700" fill="#2d3748">Project 02 · Mobile Number Validation System</text>
    <text x="40" y="64" font-size="12.5" fill="#5b6b82">International format check and country calling code separation</text>

    <line x1="120" y1="130" x2="760" y2="130" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="40" y="96" width="140" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="110" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#3776ab">1. Input</text>
    <text x="110" y="145" text-anchor="middle" font-size="11" fill="#5b6b82">Optional "+"</text>

    <rect x="205" y="96" width="140" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="275" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#0d9488">2. Digits Only</text>
    <text x="275" y="145" text-anchor="middle" font-size="11" fill="#5b6b82">Filter chars</text>

    <rect x="370" y="96" width="140" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="440" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706">3. Length</text>
    <text x="440" y="145" text-anchor="middle" font-size="11" fill="#5b6b82">Digit count</text>

    <rect x="535" y="96" width="140" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="605" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#6366f1">4. Code Match</text>
    <text x="605" y="145" text-anchor="middle" font-size="11" fill="#5b6b82">Country prefix</text>

    <rect x="700" y="96" width="140" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="770" y="126" text-anchor="middle" font-size="13" font-weight="700" fill="#10b981">5. Output</text>
    <text x="770" y="145" text-anchor="middle" font-size="11" fill="#5b6b82">Code + Number</text>
  </g>
</svg>

</div>

# Mobile Number Validation System

A beginner project that validates an international mobile-number format and identifies a supported country calling code.

## Project Files

- [detailed_description.md](./detailed_description.md) — Requirements and examples
- [python_code.py](./python_code.py) — Starter Python file (ready for implementation)
- [output.md](./output.md) — Output log file (ready for sample output)

## Concepts

- String validation
- Country calling codes
- Digit and length checks
- Conditional statements
- Optional `+` prefixes

## How to Run

After implementing `python_code.py`:

```bash
python python_code.py
```

> This project checks format only. It does not verify whether a number is assigned or active.
