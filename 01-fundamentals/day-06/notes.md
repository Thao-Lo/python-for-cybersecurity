# Day 06 – Error Handling and Debugging

## 1. Types of Errors

| Error | Description | Example |
|---|---|---|
| Syntax error | Invalid Python syntax | Missing colon after if |
| Runtime error | Error during execution | Dividing by zero |
| Logical error | Program runs but produces incorrect results | Classifying 9.8 as High instead of Critical |

## 2. Common Python Exceptions

| Exception | Example | Reason |
|---|---|---|
| SyntaxError | `if score >= 9` | Missing colon |
| ValueError | `int("abc")` | Invalid value |
| TypeError | `"443" + 10` | Incompatible data types |
| NameError | `print(unknown)` | Undefined variable |
| IndexError | `[22, 80][5]` | Index out of range |
| KeyError | `{"ip": "10.0.0.1"}["score"]` | Missing dictionary key |
| ZeroDivisionError | `10 / 0` | Division by zero |
| AttributeError | `(123).upper()` | Attribute does not exist |
| FileNotFoundError | `open("missing.log")` | File does not exist |
| ModuleNotFoundError | `import unknown_module` | Module cannot be found |
| AssertionError | `assert 8 == 9` | Condition is False |

## 3. Reading a Traceback

Read a traceback from the bottom upwards.

- Exception type: identifies the error category.
- Error message: explains what went wrong.
- Line number: identifies where the error occurred.
- Call stack: shows the sequence of function calls.

Example:

```python
def convert_score(value):
    return float(value)

convert_score("invalid")
```

Expected error:

```text
ValueError: could not convert string to float: 'invalid'
```

## 4. Exception Handling

| Keyword | Purpose | Execution condition |
|---|---|---|
| `try` | Execute potentially failing code | Always attempted |
| `except` | Handle an exception | Matching exception occurs |
| `as` | Capture the exception object | Matching exception occurs |
| `else` | Process successful results | try completes normally |
| `finally` | Perform cleanup | Normally always executes |
| `raise` | Deliberately generate an exception | When explicitly executed |

### try and except

```python
try:
    score = float("abc")
except ValueError:
    print("Invalid input")
```

Output:

```text
Invalid input
```

### Capturing an Exception

```python
try:
    score = float("abc")
except ValueError as e:
    print(f"Error: {e}")
```

Output:

```text
Error: could not convert string to float: 'abc'
```

### try, except, else and finally

```python
try:
    score = float("9.8")
except ValueError:
    print("Invalid input")
else:
    print(f"Score: {score}")
finally:
    print("Processing completed")
```

Output:

```text
Score: 9.8
Processing completed
```

If the input is "abc":

```text
Invalid input
Processing completed
```

## 5. Handling Multiple Exceptions

### Separate Exception Handlers

```python
try:
    result = float("10") / 0
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```text
Cannot divide by zero
```

### Grouped Exception Handlers

```python
try:
    score = float(None)
except (ValueError, TypeError) as e:
    print("Invalid score")
```

Output:

```text
Invalid score
```

- Separate handlers when different errors require different responses.
- Group handlers when errors require the same response.
- Avoid bare except because it can hide unexpected problems.

## 6. Input Validation vs Exception Handling

| Concept | Purpose | Example |
|---|---|---|
| Input validation | Check whether data meets requirements | CVSS score between 0 and 10 |
| Exception handling | Respond to exceptions | Handle failed numeric conversion |
| Debugging | Identify and correct programming errors | Fix incorrect severity classification |

Successful type conversion does not guarantee valid input.

```python
score = float("12")
print(score)
print(0 <= score <= 10)
```

Output:

```text
12.0
False
```

## 7. Raising Exceptions

The raise keyword deliberately generates an exception.

```python
def validate_score(score):
    if not 0 <= score <= 10:
        raise ValueError("Invalid CVSS score")

    return score

try:
    validate_score(12)
except ValueError as e:
    print(e)
```

Output:

```text
Invalid CVSS score
```

## 8. Data Type Validation

### isinstance()

Checks whether a value belongs to a specified data type.

| Example | Expected result |
|---|---|
| `isinstance(9.8, float)` | True |
| `isinstance(9, int)` | True |
| `isinstance("9.8", float)` | False |
| `isinstance(9.8, (int, float))` | True |
| `isinstance(None, int)` | False |
| `isinstance(True, int)` | True |

Important:
- Boolean is a subclass of integer in Python.
- Explicitly reject Boolean values when validating numeric security data.

### Robust Validation Function

```python
def validate_score(score):
    if isinstance(score, bool):
        raise TypeError("Boolean values are not valid scores")

    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric")

    if not 0 <= score <= 10:
        raise ValueError("Score must be between 0 and 10")

    return float(score)
```

| Example | Expected result |
|---|---|
| `validate_score(9.8)` | 9.8 |
| `validate_score(7)` | 7.0 |
| `validate_score(0)` | 0.0 |
| `validate_score(10)` | 10.0 |
| `validate_score(-1)` | ValueError |
| `validate_score(12)` | ValueError |
| `validate_score("abc")` | TypeError |
| `validate_score(None)` | TypeError |
| `validate_score(True)` | TypeError |

## 9. Useful Functions and Statements

| Function / Statement | Purpose | Example | Expected result |
|---|---|---|---|
| `isinstance()` | Check data type | `isinstance(443, int)` | True |
| `float()` | Convert to float | `float("9.8")` | 9.8 |
| `int()` | Convert to integer | `int("443")` | 443 |
| `str()` | Convert to string | `str(443)` | "443" |
| `repr()` | Return object representation | `repr("443")` | String containing '443' with quotes |
| `get()` | Retrieve dictionary value safely | `{"ip": "10.0.0.1"}.get("score")` | None |
| `raise` | Generate an exception | `raise ValueError("Invalid")` | ValueError |
| `assert` | Verify a condition | `assert 8 >= 9` | AssertionError |
| `not` | Reverse Boolean value | `not []` | True |
| `pass` | Perform no operation | `def check(): pass` | Function returns None |

### repr() and !r

The !r conversion in an f-string uses repr() to display an object's representation.

```python
score = "9.8"

print(f"{score}")
print(f"{score!r}")
```

Output:

```text
9.8
'9.8'
```

Useful for distinguishing numeric strings from actual numbers during debugging.

## 10. return vs raise vs assert vs print

| Statement | Purpose | Example |
|---|---|---|
| `return` | Send a result back to the caller | `return False` |
| `raise` | Interrupt execution by raising an exception | `raise ValueError("Invalid")` |
| `assert` | Verify an expected condition | `assert score == 9.8` |
| `print()` | Display information | `print("Invalid score")` |

- Use return to provide reusable results.
- Use raise to signal invalid data or failed operations.
- Use assert for testing and internal assumptions.
- Use print() to display information.
- Assertions can be disabled in optimised mode.

## 11. Handling Invalid Records

Place try and except inside a loop to process each record independently.

```python
scores = [9.8, "abc", 7.5, None, 4.3]

valid_scores = []
errors = []

for score in scores:
    try:
        valid_scores.append(float(score))
    except (ValueError, TypeError):
        errors.append(score)

print(valid_scores)
print(errors)
```

Output:

```text
[9.8, 7.5, 4.3]
['abc', None]
```

This example handles conversion errors only.
Additional range validation is required for CVSS scores.

Benefits:
- Invalid records do not interrupt the entire process.
- Valid records remain available for analysis.
- Invalid records are preserved for investigation.

## 12. Importing Modules

### import

Import an entire module.

```python
import math

print(math.sqrt(16))
```

Output:

```text
4.0
```

### from ... import ...

Import a specific function or object from a module.

```python
from math import sqrt

print(sqrt(16))
```

Output:

```text
4.0
```

### import_module()

Import a module dynamically using its name as a string.

```python
from importlib import import_module

analyser = import_module("06_exercise")

print(analyser.validate_score(9.8))
```

Output:

```text
9.8
```

Useful when importing learning files whose names begin with numbers.

### Main Guard

```python
if __name__ == "__main__":
    main()
```

- Executes main() when the file is run directly.
- Prevents main() from automatically executing when imported.
- Allows functions to be imported for automated testing.

## 13. Automated Testing

### Basic Assertions

```python
assert analyser.validate_score(9.8) == 9.8
assert analyser.validate_score(0) == 0.0

print("All tests passed")
```

Output:

```text
All tests passed
```

### Custom Assertion Messages

```python
assert 8 == 9, "Unexpected result"
```

Output:

```text
AssertionError: Unexpected result
```

### Testing Expected Exceptions

```python
try:
    analyser.validate_score(-1)
except ValueError:
    print("PASS: Negative score rejected")
else:
    raise AssertionError("FAIL: Negative score accepted")
```

Output:

```text
PASS: Negative score rejected
```

### Reusable Exception Testing Function

```python
def assert_invalid_score(score, expected_exception):
    try:
        analyser.validate_score(score)
    except expected_exception:
        print(f"PASS: {score!r} rejected")
    else:
        raise AssertionError(f"FAIL: {score!r} accepted")

assert_invalid_score(-1, ValueError)
assert_invalid_score("abc", TypeError)
assert_invalid_score(None, TypeError)
```

Output:

```text
PASS: -1 rejected
PASS: 'abc' rejected
PASS: None rejected
```

## 14. Debugging with VS Code

Debugging is the process of identifying, investigating and correcting programming errors.

### Debugger Controls

| Control | Shortcut | Purpose |
|---|---|---|
| Start Debugging | F5 | Start debugging session |
| Continue | F5 | Run until the next breakpoint |
| Step Over | F10 | Execute current line without entering a function |
| Step Into | F11 | Enter a called function |
| Step Out | Shift + F11 | Finish current function and return |
| Restart | Ctrl + Shift + F5 | Restart debugging session |
| Stop | Shift + F5 | Terminate debugging session |

Shortcuts may vary on macOS.

### Debugging Panels

| Panel | Purpose |
|---|---|
| Variables | Inspect current variable values |
| Watch | Monitor variables and expressions |
| Call Stack | Inspect the sequence of function calls |
| Breakpoints | Manage execution pause locations |
| Debug Console | Evaluate Python expressions |

### Logical Error Example

Incorrect:

```python
if score >= 7:
    severity = "High"
elif score >= 9:
    severity = "Critical"
```

For score = 9.8:

```text
High
```

Correct:

```python
if score >= 9:
    severity = "Critical"
elif score >= 7:
    severity = "High"
```

Output:

```text
Critical
```

Always evaluate more restrictive severity thresholds first.

## 15. Terminal Commands

| Command | Purpose | Expected result |
|---|---|---|
| `python3 06_exercise.py` | Execute analyser | Vulnerability report |
| `python3 07_test_functions.py` | Execute automated tests | Test results |
| `python3 -m py_compile 06_exercise.py` | Check Python syntax | No output on success |
| `git status` | Check repository status | Modified and untracked files |
| `git add 01-fundamentals/day-06` | Stage Day 06 files from project root | No output on success |
| `git commit -m "Day 06: Error handling and debugging"` | Commit changes | Commit summary |
| `git push origin main` | Push commits to GitHub | Remote update confirmation |

Syntax validation does not guarantee logical correctness.

## 16. Best Practices

- Catch specific exceptions.
- Avoid unnecessary broad exception handlers.
- Separate validation, processing and reporting.
- Use raise for invalid data.
- Use assert for automated testing.
- Preserve error messages for investigation.
- Handle individual record errors inside loops.
- Never treat missing security information as safe.
- Return None when a calculated result is unavailable.
- Use the debugger to investigate logical errors.

## 17. Cybersecurity Applications

| Application | Purpose |
|---|---|
| Security log analysis | Handle malformed log entries |
| SIEM alert processing | Handle missing alert fields |
| Vulnerability management | Validate CVSS scores |
| Threat intelligence | Validate incoming threat data |
| Incident investigation | Preserve processing errors |
| Security APIs | Handle unsuccessful operations |
| Security automation | Prevent individual errors from stopping processing |
| Security reporting | Identify incomplete or rejected records |

## 18. Practical Exercise

Project: Fault-Tolerant Vulnerability Report Analyser

Program workflow:

1. Receive raw vulnerability records.
2. Validate required fields.
3. Validate CVSS score type and range.
4. Classify vulnerability severity.
5. Separate valid and invalid records.
6. Calculate severity counts and average score.
7. Identify High and Critical vulnerabilities.
8. Display processing errors.
9. Generate the final report.
10. Verify functionality using automated tests.

Expected results:

| Metric | Result |
|---|---|
| Total records | 12 |
| Valid records | 6 |
| Invalid records | 6 |
| Processing success rate | 50.00% |
| Critical | 2 |
| High | 2 |
| Medium | 1 |
| Low | 1 |
| None | 0 |
| Average valid CVSS score | 7.17 |
| Priority vulnerabilities | 4 |

## Key Takeaway

Input validation prevents invalid data from being processed.
Exception handling manages unexpected failures.
Debugging identifies and corrects programming errors.
Automated testing verifies expected behaviour.

Together, these techniques improve the reliability of cybersecurity automation scripts.
