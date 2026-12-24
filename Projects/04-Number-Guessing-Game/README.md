<div align="center">

<!-- Neumorphism Number Guessing Game Flow SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="230" viewBox="0 0 880 230" role="img" aria-label="Number Guessing Game Loop Diagram">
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

  <rect width="880" height="230" rx="24" fill="url(#bg)"/>
  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="40" y="44" font-size="20" font-weight="700" fill="#2d3748">Project 04 · Number Guessing Game</text>
    <text x="40" y="64" font-size="12.5" fill="#5b6b82">Loop, hint feedback, attempt counter, and replay option</text>

    <line x1="120" y1="128" x2="760" y2="128" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="40" y="94" width="160" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="120" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#6366f1">1. Secret Number</text>
    <text x="120" y="143" text-anchor="middle" font-size="11" fill="#5b6b82">random module</text>

    <rect x="234" y="94" width="160" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="314" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#3776ab">2. User Guess</text>
    <text x="314" y="143" text-anchor="middle" font-size="11" fill="#5b6b82">attempts += 1</text>

    <rect x="428" y="94" width="180" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="518" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706">3. Compare</text>
    <text x="518" y="143" text-anchor="middle" font-size="11" fill="#5b6b82">Too low / Too high / ==</text>

    <rect x="642" y="94" width="198" height="68" rx="16" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="741" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#10b981">4. Win &amp; Replay</text>
    <text x="741" y="143" text-anchor="middle" font-size="11" fill="#5b6b82">Show attempts · Play again?</text>

    <!-- Loop back line -->
    <path d="M518 162 L518 194 L314 194 L314 166" fill="none" stroke="#d97706" stroke-width="2.5" stroke-dasharray="6 4" stroke-linecap="round"/>
    <text x="416" y="188" text-anchor="middle" font-size="10.5" font-weight="600" fill="#d97706">repeat until correct</text>
  </g>
</svg>

</div>

# Number Guessing Game

A console game where the user guesses a randomly generated number and receives higher/lower hints.

## Project Files

- [detailed_description.md](./detailed_description.md) — Requirements and test cases
- [python_code.py](./python_code.py) — Starter Python file (ready for implementation)
- [output.md](./output.md) — Output log file (ready for sample output)

## Concepts

- `random` module
- Numeric input and validation
- Loops
- Comparisons and feedback hints
- Attempt tracking
- Play-again flow

## How to Run

After implementing `python_code.py`:

```bash
python python_code.py
```
