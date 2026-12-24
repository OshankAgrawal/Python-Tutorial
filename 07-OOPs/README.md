<div align="center">

<!-- Neumorphism OOP Four Pillars SVG -->
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="310" viewBox="0 0 900 310" role="img" aria-label="Object-Oriented Programming Four Pillars Diagram">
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

  <rect width="900" height="310" rx="26" fill="url(#bg)"/>

  <g font-family="Segoe UI, Roboto, Helvetica, Arial, sans-serif">
    <text x="42" y="48" font-size="22" font-weight="700" fill="#2d3748">07 · Object-Oriented Programming</text>
    <text x="42" y="70" font-size="13" fill="#5b6b82">Classes, objects, and the four pillars of OOP in Python</text>
    <rect x="708" y="30" width="150" height="32" rx="16" fill="#e0e5ec" filter="url(#neu-sm)"/>
    <text x="783" y="51" text-anchor="middle" font-size="11.5" font-weight="700" fill="#6366f1">5 NB · 4 .py · 1 SVG</text>

    <!-- Connector Lines -->
    <line x1="258" y1="138" x2="364" y2="178" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="258" y1="234" x2="364" y2="194" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="642" y1="138" x2="536" y2="178" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>
    <line x1="642" y1="234" x2="536" y2="194" stroke="#b9c5d6" stroke-width="3.5" stroke-linecap="round"/>

    <!-- Center Core -->
    <circle cx="450" cy="186" r="66" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="450" cy="186" r="52" fill="#dce2ea"/>
    <text x="450" y="182" text-anchor="middle" font-size="22" font-weight="700" fill="#2d3748">OOPs</text>
    <text x="450" y="202" text-anchor="middle" font-size="10.5" font-weight="600" fill="#5b6b82">Class &amp; Object</text>

    <!-- Encapsulation -->
    <rect x="42" y="102" width="222" height="72" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="72" cy="138" r="10" fill="#e11d48"/>
    <text x="92" y="133" font-size="14" font-weight="700" fill="#2d3748">01 · Encapsulation</text>
    <text x="92" y="153" font-size="11" fill="#5b6b82">Bundle data &amp; properties</text>

    <!-- Abstraction -->
    <rect x="42" y="198" width="222" height="72" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="72" cy="234" r="10" fill="#0d9488"/>
    <text x="92" y="229" font-size="14" font-weight="700" fill="#2d3748">02 · Abstraction</text>
    <text x="92" y="249" font-size="11" fill="#5b6b82">ABCs &amp; hidden details</text>

    <!-- Inheritance -->
    <rect x="636" y="102" width="222" height="72" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="666" cy="138" r="10" fill="#6366f1"/>
    <text x="686" y="133" font-size="14" font-weight="700" fill="#2d3748">03 · Inheritance</text>
    <text x="686" y="153" font-size="11" fill="#5b6b82">Reuse via super() &amp; hierarchy</text>

    <!-- Polymorphism -->
    <rect x="636" y="198" width="222" height="72" rx="18" fill="#e0e5ec" filter="url(#neu-out)"/>
    <circle cx="666" cy="234" r="10" fill="#d97706"/>
    <text x="686" y="229" font-size="14" font-weight="700" fill="#2d3748">04 · Polymorphism</text>
    <text x="686" y="249" font-size="11" fill="#5b6b82">Overriding &amp; duck typing</text>
  </g>
</svg>

</div>

# Object-Oriented Programming

Explore Python classes, objects, and the four core pillars of OOP through visual notebooks and practical Python scripts.

## Notebooks

| Notebook | Topic |
|---|---|
| [26-Introduction.ipynb](./26-Introduction.ipynb) | Introduction to objects, classes, constructors, and importing classes |
| [01_Encapsulation.ipynb](./01_Encapsulation.ipynb) | Access conventions, getters/setters, and Python `@property` |
| [02_Abstraction.ipynb](./02_Abstraction.ipynb) | Abstraction layers, abstract base classes (`ABC`), and template methods |
| [03_Inheritance.ipynb](./03_Inheritance.ipynb) | Single, multilevel, hierarchical, multiple inheritance, and `super()` |
| [04_Polymorphism.ipynb](./04_Polymorphism.ipynb) | Method overriding, duck typing, and built-in polymorphism |

## Python Example Files & Visual Asset

| File | Description |
|---|---|
| [atm.py](./atm.py) | `ATM` class with card activation, deposits, withdrawals, and balance checks |
| [atm2.py](./atm2.py) | Enhanced `ATM` class using `__init__`, protected attributes, and auto-incremented account numbers |
| [car.py](./car.py) | `Car3` class with car info and average speed calculation |
| [fr.py](./fr.py) | `Fraction` class with validation and operator overloading (`__str__`, `__add__`, etc.) |
| [OOPs_Concepts.svg](./OOPs_Concepts.svg) | Standalone circular overview diagram of the six OOP concepts |

## Key Concepts

- Classes and objects
- Attributes, methods, and constructors (`__init__`)
- Operator overloading (dunder methods)
- Encapsulation, abstraction, inheritance, and polymorphism

## Practice

- Modify [atm.py](./atm.py) or [atm2.py](./atm2.py) to validate positive transactions and insufficient balances.
- Improve [car.py](./car.py) to calculate or compare the speed of multiple cars.
- Extend [fr.py](./fr.py) with subtraction, multiplication, and division examples.
- Try the [Basic ATM System](../Projects/05-Basic-ATM-System/) as a larger console-project application.
