# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a multi-project repository containing three independent programs:

1. **Java Calculator** (`src/Calculator.java`) - Console-based mathematical expression evaluator
2. **Spring Clock** (`index.html`) - Web-based animated clock with spring/nature theme
3. **Python Quicksort** (`quicksort.py`) - Dual implementation of quicksort algorithm with testing

## Common Development Commands

### Java Calculator

**Compile and run**:
```bash
javac src/Calculator.java
java -cp src Calculator
```

Enter mathematical expressions at the prompt (e.g., `2+3*4`, `(10-5)/2`). Type `exit` to quit.

**Clean compiled files**:
```bash
rm src/*.class
```

### Spring Clock

Open the standalone HTML file in any modern browser:
```bash
start index.html        # Windows
open index.html         # macOS
xdg-open index.html     # Linux
```

Or serve it locally:
```bash
python3 -m http.server 8000
# Navigate to http://localhost:8000/index.html
```

### Python Quicksort

**Run tests**:
```bash
python quicksort.py
# or
python3 quicksort.py
```

This executes the test suite with 9 test cases and performance benchmarks.

## Architecture Highlights

### Calculator - Recursive Descent Parser

Three-level precedence hierarchy:
1. `parseExpression()` - Addition/subtraction
2. `parseTerm()` - Multiplication/division
3. `parseFactor()` - Numbers, parentheses, unary operators

Grammar:
```
expression := term (('+' | '-') term)*
term := factor (('*' | '/') factor)*
factor := number | '(' expression ')' | ('-' | '+') factor
```

### Clock - Vanilla Web App

Single HTML file with embedded CSS and JavaScript. Features:
- Digital display (HH:MM:SS) with date
- Analog clock with rotating hands
- Animated background (clouds, sun, flowers)
- Responsive design (breakpoint at 768px)

Updates every 1000ms via `setInterval()`.

### Quicksort - Two Implementations

1. **`quicksort(arr)`** - Returns new sorted list (functional)
   - Middle element pivot
   - Uses list comprehensions
   - O(n) extra space

2. **`quicksort_inplace(arr, low, high)`** - Modifies array in-place
   - Last element pivot
   - Lomuto partition scheme
   - O(log n) space (recursion stack only)

Both have average O(n log n), worst-case O(n²) complexity.

## Key Files

| File | Purpose |
|------|---------|
| `src/Calculator.java` | Calculator with REPL interface |
| `index.html` | Complete clock web app |
| `quicksort.py` | Sorting implementations and tests |
| `README.md` | Detailed calculator documentation |

## Important Notes

### Permissions

`.claude/settings.local.json` restricts Claude Code to:
- Java compilation (`javac`)
- Git operations (`git commit`, `git push`)
- MCP server management (`claude mcp`)
- HTTP requests (`curl`)

### Implementation Details

- Calculator uses Java `double` (standard floating-point behavior)
- Clock has no build step - pure HTML/CSS/JS
- Quicksort includes Windows UTF-8 console fix
- Test suite validates both implementations against Python's `sorted()`
