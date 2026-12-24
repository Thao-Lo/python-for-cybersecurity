Best practice: Use return for processing and calculations. Use print() when you need to display information.

# Day 5 – Functions and Reusable Code

## Functions
- Reusable blocks of code.
- Defined using the def keyword. => def snack_case(parameter if any): 
- Function bodies execute when called.
- Reduce duplicated code.
- DRY: Don't Repeat Yourself.

## Parameters and Arguments
- Parameter: Variable defined in a function.
- Argument: Actual value passed to a function.
- Positional arguments depend on order.
- Keyword arguments specify parameter names.
- Default parameters provide fallback values.

## Return Values
- return sends a result back to the caller.
- return terminates the current function.
- Functions without an explicit return value
  return None.
- print() displays information.
- return allows results to be reused.
- Functions can return strings, numbers,
  Booleans, lists, tuples, sets and dictionaries.

## Variable Scope
- Local variables belong to a function.
- Global variables exist at module level.
- global allows modification of global variables.
- Prefer parameters and return values instead
  of modifying global variables.

## Function Best Practices
- Use descriptive snake_case names.
- Give each function one clear responsibility.
- Avoid unnecessary duplicated code.
- Use docstrings to explain functions.
- Use type hints to improve readability.
- Type hints are not enforced automatically.

## Main Function
- main() coordinates program execution.
- if __name__ == "__main__": main()
- Prevents main() from automatically executing
  when the file is imported.

## Basic Unit Testing
- assert checks whether a condition is True.
- A failed assertion raises AssertionError.
- Functions can be tested independently.
- Assertions are not production input validation.

## Cybersecurity Applications
- Reusable input validation.
- Vulnerability severity classification.
- Security log processing.
- Vulnerability report generation.
- Modular security automation.
- Automated unit and regression testing.

## Practical Exercise
Build a Modular Vulnerability Report Analyser.