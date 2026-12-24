<div align="center">

<!-- Neumorphism Exception Handling Flow SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="270" viewBox="0 0 900 270" role="img" aria-label="Exception Handling Flow Diagram">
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
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">06 · Exception Handling</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Detect runtime errors gracefully and keep programs safe</text>
    <rect x="742" y="30" width="116" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="800" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#e11d48">1 Notebook</text>

    <!-- Connector Lines -->
    <line x1="208" y1="168" x2="262" y2="168" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <path d="M262 168 L262 128 L312 128" fill="none" stroke="#e11d48" stroke-width="3" stroke-linecap="round"/>
    <path d="M262 168 L262 208 L312 208" fill="none" stroke="#10b981" stroke-width="3" stroke-linecap="round"/>
    <path d="M512 128 L560 128 L560 168 L612 168" fill="none" stroke="#b9c5d6" stroke-width="3" stroke-linecap="round"/>
    <path d="M512 208 L560 208 L560 168" fill="none" stroke="#b9c5d6" stroke-width="3" stroke-linecap="round"/>

    <!-- try -->
    <rect x="42" y="130" width="168" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="126" y="162" text-anchor="middle" font-size="16" font-weight="700" fill="#3776ab">try:</text>
    <text x="126" y="184" text-anchor="middle" font-size="11.5" fill="#5b6b82">Run risky code</text>

    <!-- except -->
    <rect x="312" y="96" width="200" height="64" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="412" y="124" text-anchor="middle" font-size="15" font-weight="700" fill="#e11d48">except Error:</text>
    <text x="412" y="144" text-anchor="middle" font-size="11" fill="#5b6b82">If an exception occurs</text>

    <!-- else -->
    <rect x="312" y="176" width="200" height="64" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="412" y="204" text-anchor="middle" font-size="15" font-weight="700" fill="#10b981">else:</text>
    <text x="412" y="224" text-anchor="middle" font-size="11" fill="#5b6b82">If no exception occurs</text>

    <!-- finally -->
    <rect x="612" y="130" width="246" height="76" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="735" y="162" text-anchor="middle" font-size="16" font-weight="700" fill="#6366f1">finally:</text>
    <text x="735" y="184" text-anchor="middle" font-size="11.5" fill="#5b6b82">Always runs (cleanup)</text>
  </g>
</svg>

</div>

# Exception Handling

Learn how to detect runtime errors and keep programs from terminating unexpectedly.

## Notebook

| Notebook | Topic |
|---|---|
| [25-exception-completed.ipynb](./25-exception-completed.ipynb) | Errors vs exceptions, built-in exceptions, `try`, `except`, `else`, `finally`, and raising errors |

## Practice Goal

Add validation for the likely failure cases in your own programs instead of relying only on generic error handling.

## Practice

- [Exception Handling Assignment](../Assignments/10-Exception-Handling-Assignment.ipynb)
- [Exception Handling Exercise](../Exercise/17-exception-handling.ipynb)
- [File Handling Practice](../05-File-Handling/)
