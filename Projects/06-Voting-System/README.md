<div align="center">

<!-- Neumorphism Voting System Flow SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="220" viewBox="0 0 880 220" role="img" aria-label="Voting System Flow Diagram">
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

  <rect width="880" height="220" rx="24" fill="url(#bg)"/>
  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="40" y="44" font-size="20" font-weight="700" fill="#2d3748">Project 06 · Voting System Using Lists</text>
    <text x="40" y="64" font-size="12.5" fill="#5b6b82">Record votes, prevent repeat voting, compute percentages, and detect ties</text>

    <line x1="120" y1="134" x2="760" y2="134" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="40" y="96" width="166" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="123" y="128" text-anchor="middle" font-size="13.5" font-weight="700" fill="#3776ab">1. Candidates</text>
    <text x="123" y="148" text-anchor="middle" font-size="11" fill="#5b6b82">Defined in a list</text>

    <rect x="240" y="96" width="184" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="332" y="128" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0d9488">2. Cast &amp; Verify</text>
    <text x="332" y="148" text-anchor="middle" font-size="11" fill="#5b6b82">Check repeat votes</text>

    <rect x="458" y="96" width="166" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="541" y="128" text-anchor="middle" font-size="13.5" font-weight="700" fill="#d97706">3. Counters</text>
    <text x="541" y="148" text-anchor="middle" font-size="11" fill="#5b6b82">Tally &amp; % share</text>

    <rect x="658" y="96" width="182" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="749" y="128" text-anchor="middle" font-size="13.5" font-weight="700" fill="#10b981">4. Results</text>
    <text x="749" y="148" text-anchor="middle" font-size="11" fill="#5b6b82">Winner or tie check</text>
  </g>
</svg>

</div>

# Voting System

A beginner-friendly console simulation that records votes for predefined candidates and calculates results.

## Project Files

- [detailed-description.md](./detailed-description.md) — Requirements and test cases
- [python_code.py](./python_code.py) — Starter Python file (ready for implementation)
- [output.md](./output.md) — Output log file (ready for sample output)

## Concepts

- Lists and counters
- Menu selection
- Repeat-vote check (basic simulation)
- Input validation
- Percentages
- Winner and tie detection

## How to Run

After implementing `python_code.py`:

```bash
python python_code.py
```

> This project is only for learning Python. It must not be used for a real election or to store sensitive voter information.
