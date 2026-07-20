# Longest Valid Parentheses

Given a string containing just the characters `(` and `)`, return the length
of the longest valid (well-formed) parentheses substring.

## Examples

| Input        | Output | Explanation                          |
|--------------|--------|---------------------------------------|
| `"(()"`      | 2      | Longest valid substring is `"()"`     |
| `")()())"`    | 4      | Longest valid substring is `"()()"`   |
| `""`          | 0      | Empty string                          |

## Approach

Stack-based solution:

1. Push `-1` onto the stack as a base index.
2. Iterate through the string:
   - If the character is `(`, push its index.
   - If the character is `)`, pop the stack:
     - If the stack becomes empty, push the current index (new base).
     - Otherwise, update `max_len` with `current_index - stack[-1]`.

**Time complexity:** O(n)
**Space complexity:** O(n)

## Files

- `solution.py` — the implementation
- `test_solution.py` — unit tests (unittest)

## Running

```bash
python solution.py          # runs the example cases
python -m unittest test_solution.py -v   # runs the test suite
```

