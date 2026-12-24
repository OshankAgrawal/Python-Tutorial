<div align="center">

<!-- Neumorphism Basic ATM System Diagram SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="880" height="230" viewBox="0 0 880 230" role="img" aria-label="Basic ATM System State Diagram">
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
    <text x="40" y="44" font-size="20" font-weight="700" fill="#2d3748">Project 05 · Basic ATM System</text>
    <text x="40" y="64" font-size="12.5" fill="#5b6b82">PIN authentication followed by a menu-driven transaction loop</text>

    <rect x="40" y="96" width="170" height="92" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="125" y="132" text-anchor="middle" font-size="14" font-weight="700" fill="#e11d48">PIN Auth</text>
    <text x="125" y="152" text-anchor="middle" font-size="11" fill="#5b6b82">Verify PIN before</text>
    <text x="125" y="167" text-anchor="middle" font-size="11" fill="#5b6b82">menu access</text>

    <line x1="210" y1="142" x2="254" y2="142" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <rect x="254" y="88" width="586" height="108" rx="20" fill="#dce2ea"/>
    <text x="547" y="112" text-anchor="middle" font-size="11.5" font-weight="700" fill="#5b6b82" letter-spacing="0.8">ATM MENU OPTIONS</text>

    <rect x="274" y="126" width="102" height="52" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="325" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#3776ab">Balance</text>

    <rect x="386" y="126" width="102" height="52" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="437" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0d9488">Withdraw</text>

    <rect x="498" y="126" width="102" height="52" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="549" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#10b981">Deposit</text>

    <rect x="610" y="126" width="110" height="52" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="665" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#d97706">Change PIN</text>

    <rect x="730" y="126" width="90" height="52" rx="14" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="775" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#e11d48">Exit</text>
  </g>
</svg>

</div>

# Basic ATM System

A command-line ATM simulation for practicing menus, authentication, and account transactions.

## Project Files

- [detailed_description.md](./detailed_description.md) — Requirements, flowchart, test cases, and development guide
- [python_code.py](./python_code.py) — Starter Python file (ready for implementation)
- [output.md](./output.md) — Output log file (ready for sample output)

## Features

- PIN authentication
- Balance check
- Withdrawal with balance validation
- Deposit with amount validation
- PIN change with confirmation check
- Exit and input validation

## How to Run

After implementing `python_code.py`:

```bash
python python_code.py
```

> This is an educational simulation and does not represent a real or secure banking system.
