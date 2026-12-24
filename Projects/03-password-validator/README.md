<div align="center">

<!-- Neumorphism Password Validator Rules SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="220" viewBox="0 0 880 220" role="img" aria-label="Password Validation Rule Checks Diagram">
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
    <text x="40" y="44" font-size="20" font-weight="700" fill="#2d3748">Project 03 · Password Validation System</text>
    <text x="40" y="64" font-size="12.5" fill="#5b6b82">Multi-rule validation checking length and character categories</text>

    <rect x="40" y="96" width="148" height="84" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="114" y="132" text-anchor="middle" font-size="13.5" font-weight="700" fill="#3776ab">Password</text>
    <text x="114" y="152" text-anchor="middle" font-size="11" fill="#5b6b82">Non-empty input</text>

    <line x1="188" y1="138" x2="220" y2="138" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="220" y="92" width="440" height="92" rx="20" fill="#dce2ea"/>
    <rect x="236" y="106" width="128" height="28" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="300" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#3776ab">✓ Length</text>
    <rect x="376" y="106" width="128" height="28" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="440" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0d9488">✓ Uppercase</text>
    <rect x="516" y="106" width="128" height="28" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="580" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#6366f1">✓ Lowercase</text>

    <rect x="300" y="144" width="134" height="28" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="367" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#d97706">✓ Digit (0–9)</text>
    <rect x="446" y="144" width="134" height="28" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="513" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#e11d48">✓ Special Char</text>

    <line x1="660" y1="138" x2="692" y2="138" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="692" y="96" width="148" height="84" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="766" y="132" text-anchor="middle" font-size="13.5" font-weight="700" fill="#10b981">Result</text>
    <text x="766" y="152" text-anchor="middle" font-size="11" fill="#5b6b82">Pass or feedback</text>
  </g>
</svg>

</div>

# Password Validation System

A beginner project that checks passwords against length and character requirements.

## Project Files

- [detailed_description.md](./detailed_description.md) — Requirements, bonus challenges, and test cases
- [python_code.py](./python_code.py) — Starter Python file (ready for implementation)
- [output.md](./output.md) — Output log file (ready for sample output)

## Concepts

- String length
- Character classification (uppercase, lowercase, digit, special character)
- Logical operators
- Multiple validation checks
- Clear error reporting

## How to Run

After implementing `python_code.py`:

```bash
python python_code.py
```

> This project demonstrates basic format validation and should not be used as a production authentication system.
