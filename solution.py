"""
Longest Valid Parentheses

Given a string containing just the characters '(' and ')', return the
length of the longest valid (well-formed) parentheses substring.

Approach: Stack-based.
We push indices onto a stack. The stack always keeps a "base" index
(the index just before the start of a potential valid substring) at
the bottom.

- Push index of every '(' onto the stack.
- On ')':
    - Pop the stack.
    - If the stack becomes empty, push the current index as the new
      base (this ')' cannot be matched).
    - Otherwise, the current valid length is
      current_index - stack[-1] (the new top after popping).

Time complexity:  O(n)
Space complexity: O(n)
"""

from typing import List


def longest_valid_parentheses(s: str) -> int:
    max_len = 0
    stack: List[int] = [-1]  # base index, so length calc works from the start

    for i, ch in enumerate(s):
        if ch == '(':
            stack.append(i)
        else:  # ch == ')'
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                max_len = max(max_len, i - stack[-1])

    return max_len


if __name__ == "__main__":
    examples = ["(()", ")()())", ""]
    for ex in examples:
        print(f's = "{ex}" -> {longest_valid_parentheses(ex)}')
