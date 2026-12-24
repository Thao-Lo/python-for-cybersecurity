# Day 4 – Python Data Structures

## Lists []
- Ordered and mutable collections.
- Allow duplicate values.
- Indexing starts from zero.
- Negative indexing accesses items from the end.
- Slicing: list[start:stop:step].
- The stop index is excluded.

### List Methods
- append(): Add an item.
- extend(): Add multiple items.
- insert(): Insert at a specific index.
- remove(): Remove a matching value.
- pop(): Remove and return an item.
- sort(): Sort the list in place.
- reverse(): Reverse the list in place.
- count(): Count occurrences.

## Tuples ()
- Ordered and immutable collections.
- Allow duplicate values.
- Useful for fixed records.
- Single-element tuple requires a comma.
- Tuple unpacking assigns elements to variables.

## Sets {}, empty set set()
- Unordered collections of unique elements.
- Automatically remove duplicates.
- Do not support indexing.
- add(): Add an element.
- remove(): Remove an element.
- discard(): Remove without error if missing.
- Empty set: set().

### Set Operations
- Union (|): All unique elements.
- Intersection (&): Common elements.
- Difference (-): Elements only in the first set.
- Symmetric difference (^): Non-common elements.

## Dictionaries {}
- Store key-value pairs.
- Mutable and preserve insertion order.
- Keys must be unique.
- get(): Safely retrieve a value.
- keys(): Retrieve keys.
- values(): Retrieve values.
- items(): Retrieve key-value pairs.
- update(): Add or update entries.

## Nested Data Structures
- List of dictionaries.
- Dictionary containing lists.
- Useful for structured security data.

## Useful Functions and Operators
- len(): Number of elements.
- sum(): Sum of numeric elements.
- max(): Highest value.
- min(): Lowest value.
- enumerate(): Iterate with index and value.
- in: Check membership.
- not in: Check absence.

## Cybersecurity Applications
- Processing authentication logs.
- Identifying unique IP addresses.
- Counting failed login attempts.
- Comparing vulnerability scan results.
- Processing structured security alerts.
- Generating security analysis reports.

## Practical Exercise
Build a Security Log Analyser.