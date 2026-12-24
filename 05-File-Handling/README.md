<div align="center">

<!-- Neumorphism File Handling Lifecycle SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260" role="img" aria-label="File Handling Lifecycle and Modes Diagram">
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

  <rect width="900" height="260" rx="26" fill="url(#bg)"/>

  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">05 · File Handling</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Open, read, write, append, and safely close text files</text>
    <rect x="720" y="30" width="138" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="789" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0d9488">1 NB · 4 .txt files</text>

    <!-- Track -->
    <line x1="160" y1="145" x2="740" y2="145" stroke="#b9c5d6" stroke-width="4" stroke-linecap="round"/>

    <!-- Step 1: open() -->
    <rect x="42" y="106" width="168" height="78" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="126" y="138" text-anchor="middle" font-size="15" font-weight="700" fill="#3776ab">open()</text>
    <text x="126" y="159" text-anchor="middle" font-size="11.5" fill="#5b6b82">with open(path, mode)</text>

    <!-- Step 2: Modes -->
    <rect x="248" y="96" width="404" height="98" rx="20" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="450" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#5b6b82" letter-spacing="0.8">FILE MODES</text>
    <rect x="268" y="134" width="108" height="44" rx="12" fill="#dce2ea"/>
    <text x="322" y="153" text-anchor="middle" font-size="13" font-weight="700" fill="#0d9488">"r" Read</text>
    <text x="322" y="170" text-anchor="middle" font-size="10.5" fill="#5b6b82">load content</text>
    <rect x="396" y="134" width="108" height="44" rx="12" fill="#dce2ea"/>
    <text x="450" y="153" text-anchor="middle" font-size="13" font-weight="700" fill="#e11d48">"w" Write</text>
    <text x="450" y="170" text-anchor="middle" font-size="10.5" fill="#5b6b82">overwrite file</text>
    <rect x="524" y="134" width="108" height="44" rx="12" fill="#dce2ea"/>
    <text x="578" y="153" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706">"a" Append</text>
    <text x="578" y="170" text-anchor="middle" font-size="10.5" fill="#5b6b82">add to end</text>

    <!-- Step 3: close() -->
    <rect x="690" y="106" width="168" height="78" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <text x="774" y="138" text-anchor="middle" font-size="15" font-weight="700" fill="#10b981">close()</text>
    <text x="774" y="159" text-anchor="middle" font-size="11.5" fill="#5b6b82">automatic with `with`</text>

    <!-- Sample files bar -->
    <rect x="42" y="210" width="816" height="30" rx="15" fill="#dce2ea"/>
    <text x="450" y="229" text-anchor="middle" font-size="11.5" font-weight="600" fill="#5b6b82">Sample Files: file1.txt  ·  file2.txt  ·  file3.txt  ·  file4.txt</text>
  </g>
</svg>

</div>

# File Handling

Learn how to create, open, read, write, append, and manage files from Python.

## Notebook

| Notebook | Topic |
|---|---|
| [24-File-Handling.ipynb](./24-File-Handling.ipynb) | Opening, closing, file properties, reading, writing, and appending |

## Practice Files

This folder contains `file1.txt`, `file2.txt`, `file3.txt`, and `file4.txt` for examples and exercises.

## Safety Tip

Use the `with` statement so files close automatically, and be careful with write mode (`"w"`), which overwrites existing content.

## Practice

- [File Handling Assignment](../Assignments/09-File-Handling-Assignment.ipynb)

You can also use the practice files above to build programs that:

- Read and count lines or words in a text file.
- Write generated output to a new file.
- Append results without overwriting existing content.
- Use `try` and `except` to handle missing files.
