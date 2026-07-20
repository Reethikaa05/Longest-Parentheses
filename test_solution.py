import unittest

from solution import longest_valid_parentheses


class TestLongestValidParentheses(unittest.TestCase):

    def test_example_1(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)

    def test_example_2(self):
        self.assertEqual(longest_valid_parentheses(")()())"), 4)

    def test_example_3(self):
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_all_valid(self):
        self.assertEqual(longest_valid_parentheses("()()()"), 6)

    def test_all_invalid(self):
        self.assertEqual(longest_valid_parentheses(")))((("), 0)

    def test_nested(self):
        self.assertEqual(longest_valid_parentheses("(()())"), 6)

    def test_single_char(self):
        self.assertEqual(longest_valid_parentheses("("), 0)
        self.assertEqual(longest_valid_parentheses(")"), 0)

    def test_mixed(self):
        self.assertEqual(longest_valid_parentheses("()(()"), 2)
        self.assertEqual(longest_valid_parentheses("()(())"), 6)


if __name__ == "__main__":
    unittest.main()
