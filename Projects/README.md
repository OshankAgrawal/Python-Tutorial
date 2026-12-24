<div align="center">

<!-- Neumorphism Mini Projects Showcase SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="290" viewBox="0 0 900 290" role="img" aria-label="Python Mini Projects Showcase">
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

  <rect width="900" height="290" rx="26" fill="url(#bg)"/>

  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">Python Mini Projects</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Six console project briefs with starter Python files and output logs</text>
    <rect x="742" y="30" width="116" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="800" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#10b981">6 Projects</text>

    <!-- Row 1 -->
    <rect x="42" y="96" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="64" y="126" font-size="14" font-weight="700" fill="#3776ab">01 · Email Validator</text>
    <text x="64" y="148" font-size="11.5" fill="#5b6b82">Strings · @ count · domain rules</text>

    <rect x="322" y="96" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="344" y="126" font-size="14" font-weight="700" fill="#0d9488">02 · Phone Validator</text>
    <text x="344" y="148" font-size="11.5" fill="#5b6b82">Calling codes · length · digits</text>

    <rect x="602" y="96" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="624" y="126" font-size="14" font-weight="700" fill="#6366f1">03 · Password Validator</text>
    <text x="624" y="148" font-size="11.5" fill="#5b6b82">Length · case · digits · symbols</text>

    <!-- Row 2 -->
    <rect x="42" y="188" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="64" y="218" font-size="14" font-weight="700" fill="#d97706">04 · Number Guessing Game</text>
    <text x="64" y="240" font-size="11.5" fill="#5b6b82">random · loops · hints · attempts</text>

    <rect x="322" y="188" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="344" y="218" font-size="14" font-weight="700" fill="#e11d48">05 · Basic ATM System</text>
    <text x="344" y="240" font-size="11.5" fill="#5b6b82">PIN auth · menu · transactions</text>

    <rect x="602" y="188" width="256" height="74" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="624" y="218" font-size="14" font-weight="700" fill="#10b981">06 · Voting System</text>
    <text x="624" y="240" font-size="11.5" fill="#5b6b82">Lists · counters · ties · %</text>
  </g>
</svg>

</div>

# Python Mini Projects

Apply Python concepts in small console applications. Each project includes a detailed requirement document, a starter `python_code.py` file, and an `output.md` file ready for your sample output.

> Note: Currently, `python_code.py` and `output.md` are empty starter files in each project folder, ready for you to implement and document.

| Project | Main Concepts | Brief |
|---|---|---|
| [Email Validator](./01-Email-validator/) | Strings and input validation | `detailed_description.md` |
| [Phone Number Validator](./02-phone-number-validator/) | Calling codes and string validation | `detailed_description.md` |
| [Password Validator](./03-password-validator/) | Character checks and logical conditions | `detailed_description.md` |
| [Number Guessing Game](./04-Number-Guessing-Game/) | Random numbers, loops, and comparisons | `detailed_description.md` |
| [Basic ATM System](./05-Basic-ATM-System/) | Menus, authentication, and transactions | `detailed_description.md` |
| [Voting System](./06-Voting-System/) | Lists, vote counts, validation, and ties | `detailed-description.md` |

## Suggested Project Workflow

1. Read the problem statement and requirements.
2. Identify inputs, outputs, and edge cases.
3. Break validation or calculations into reusable functions.
4. Implement your solution in `python_code.py`.
5. Test valid, invalid, and edge-case inputs, and record sample output in `output.md`.
