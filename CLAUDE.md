# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a multi-project repository containing:

1. **Java Calculator** (`src/Calculator.java`) - A console-based mathematical expression evaluator using a recursive descent parser
2. **Spring Clock** (`index.html`) - A web-based animated clock with spring/nature theme
3. **Python Quicksort** (`quicksort.py`) - Dual implementation of the quicksort algorithm with comprehensive testing

## Common Development Commands

### Java Calculator

**Compile**:
```bash
javac src/Calculator.java
```

**Run**:
```bash
java -cp src Calculator
```

**Run and Test** (interactive REPL):
```bash
java -cp src Calculator
```
Then enter mathematical expressions at the prompt (e.g., `2+3*4`, `(10-5)/2`, `-3.5 * 4`)

**Clean up compiled files**:
```bash
rm src/*.class
```

### Spring Clock

The web clock is a standalone HTML file (`index.html`) with no build step required. Open directly in any modern browser:
```bash
# Option 1: Direct file opening
open index.html  # macOS
xdg-open index.html  # Linux
start index.html  # Windows

# Option 2: Simple HTTP server
python3 -m http.server 8000
# Then navigate to http://localhost:8000/index.html
```

### Python Quicksort

**Run tests and demonstrations**:
```bash
python quicksort.py
# or
python3 quicksort.py
```

This executes the `test_quicksort()` function which:
- Tests both implementations (new list and in-place) with 9 test cases
- Validates results against Python's built-in `sorted()`
- Runs performance benchmarks on arrays of size 100, 1000, and 5000
- Displays Chinese text correctly on Windows console

## Architecture and Design Patterns

### Calculator Architecture

**Pattern**: Recursive Descent Parser

The calculator uses a traditional recursive descent parser with operator precedence levels:

1. **`parseExpression()`** - Lowest precedence (handles `+` and `-`)
2. **`parseTerm()`** - Medium precedence (handles `*` and `/`)
3. **`parseFactor()`** - Highest precedence (handles numbers, parentheses, unary operators)

**Key Implementation Details**:
- Single-pass parsing with position tracking (`pos` and `currentChar`)
- Error handling with explicit exceptions for division by zero and syntax errors
- Supports floating-point arithmetic with standard Java `double` type
- Handles negative numbers and nested parentheses correctly

**Expression Grammar**:
```
expression := term (('+' | '-') term)*
term := factor (('*' | '/') factor)*
factor := number | '(' expression ')' | ('-' | '+') factor
number := digit+ ('.' digit+)?
```

### Clock Architecture

**Technologies**: Pure HTML5, CSS3, and vanilla JavaScript (no frameworks)

**Components**:
- **Digital Clock Display** - Real-time HH:MM:SS with date and day of week
- **Analog Clock** - Three rotating hands (hour, minute, second) with SVG-style rendering using CSS transforms
- **Animated Background** - Floating clouds, rotating sun, and decorative flowers
- **Responsive Design** - Adapts between desktop and mobile views at 768px breakpoint

**State Management**:
- Clock updates every 1000ms via `setInterval()`
- All state derived from current system time (no persistent storage)
- DOM updates only for changed values (minor optimization)

### Quicksort Architecture

**Pattern**: Divide and Conquer

The implementation provides two distinct quicksort approaches:

1. **`quicksort(arr)`** - Functional style returning a new sorted list
   - Uses list comprehensions for partitioning
   - Selects middle element as pivot
   - Creates three partitions: left (< pivot), middle (= pivot), right (> pivot)
   - Recursively sorts left and right, then concatenates results
   - More readable but uses O(n) extra space

2. **`quicksort_inplace(arr, low, high)`** - Traditional in-place sorting
   - Modifies the original array directly
   - Uses `partition(arr, low, high)` helper function
   - Selects last element as pivot
   - Lomuto partition scheme with two-pointer technique
   - Space-efficient O(log n) for recursion stack only

**Key Implementation Details**:
- Both methods have average time complexity O(n log n), worst case O(n²)
- Comprehensive test suite with edge cases: empty arrays, single elements, duplicates, negative numbers, floats
- Performance benchmarking compares both approaches across different array sizes
- Windows UTF-8 encoding fix for proper Chinese character display in console

## Key Files and Their Responsibilities

| File | Purpose | Key Functions/Sections |
|------|---------|----------------------|
| `src/Calculator.java` | Main calculator logic | `main()`, `evaluate()`, `parseExpression()`, `parseTerm()`, `parseFactor()` |
| `quicksort.py` | Sorting algorithm implementations | `quicksort()`, `quicksort_inplace()`, `partition()`, `test_quicksort()` |
| `index.html` | Clock web app (all-in-one) | `updateClock()`, CSS animations, clock hand positioning |
| `README.md` | Project documentation | Feature list, grammar rules, usage examples, implementation details |
| `.claude/settings.local.json` | Claude permissions config | Specifies allowed operations for Claude Code agent |

## Important Notes

### Java Calculator
- **Supported Operations**: `+`, `-`, `*`, `/`, parentheses `()`, unary operators
- **Input Validation**: Errors thrown for division by zero and invalid syntax
- **Floating-Point**: Uses Java `double` (may have standard floating-point precision issues)
- **No External Dependencies**: Uses only `java.util.Scanner`

### Spring Clock
- **No Build Step**: Pure static HTML file, no compilation needed
- **Browser Compatibility**: Works in any modern browser (ES5+)
- **Animation Performance**: Uses CSS animations and `setInterval` (consider RequestAnimationFrame if optimizing)
- **Responsive**: Mobile-friendly design with media queries

### Python Quicksort
- **Two Implementations**: Functional (new list) vs. in-place (memory-efficient) approaches
- **Automatic Testing**: Running the script executes comprehensive test suite with 9 test cases
- **No Dependencies**: Pure Python 3, uses only standard library modules (`sys`, `io`, `random`, `time`)
- **Windows UTF-8 Support**: Includes encoding fix for proper Chinese character display on Windows console
- **Performance Metrics**: Built-in benchmarking for comparing algorithm performance at different scales

## Configuration

The `.claude/settings.local.json` file restricts Claude Code operations to:
- Java compilation with `javac`
- MCP server management (`claude mcp add/list`)

This is a security constraint - respect these permissions when making changes.

## Development Considerations

1. **Testing**: No automated test framework exists. Test the calculator manually via the REPL by entering expressions and verifying outputs match the test cases in README.md.

2. **Code Style**: Both files follow clear naming conventions and include comments. Maintain this consistency.

3. **Operator Precedence**: When modifying the calculator, remember that operator precedence is implemented through the parser structure (lower precedence = higher in call stack).

4. **Clock Timing**: The clock updates on a 1-second interval. If adding real-time features (sub-second precision), consider using `requestAnimationFrame` instead.

5. **Floating-Point Math**: The calculator uses Java `double` for all arithmetic. Be aware of potential precision issues with very small/large numbers.

6. **Pivot Selection**: The quicksort implementations use different pivot strategies (middle element vs. last element). The middle element approach can help avoid worst-case O(n²) behavior on already-sorted data.

7. **Algorithm Trade-offs**: Choose `quicksort()` for readability and when creating new sorted lists is acceptable. Choose `quicksort_inplace()` when memory efficiency is critical or when sorting large datasets.
