"""
Day 24 — 2026-12-01
NeetCode 150 — Stack
Problem: Generate Parentheses (LeetCode 22)

Problem statement:
Given n pairs of parentheses, write a function to generate all
combinations of well-formed parentheses.

Example 1:
    Input: n = 3
    Output: ["((()))", "(()())", "(())()", "()(())", "()()()"]

Example 2:
    Input: n = 1
    Output: ["()"]

Constraints:
    1 <= n <= 8

Solution approach:
    Backtracking. Build the string one character at a time and only
    ever add a character that keeps the prefix valid:
      - Add '(' if we have used fewer than n open parens.
      - Add ')' if the number of close parens used is less than the
        number of open parens used (so we never close more than opened).
    When the string reaches length 2*n it is complete and well-formed.

Complexity:
    Time:  O(4^n / sqrt(n)) — the number of valid combinations is the
           n-th Catalan number, and each one costs O(n) to build.
    Space: O(n) for the recursion depth / current string, plus O(4^n /
           sqrt(n)) to store all the results.
"""


def generate_parentheses(n: int) -> list[str]:
    """Return all combinations of n pairs of well-formed parentheses."""
    result: list[str] = []

    def backtrack(current: list[str], open_count: int, close_count: int) -> None:
        # Base case: a complete string of length 2*n is well-formed.
        if len(current) == 2 * n:
            result.append("".join(current))
            return
        # We may still open a paren if we have not used all n.
        if open_count < n:
            current.append("(")
            backtrack(current, open_count + 1, close_count)
            current.pop()
        # We may close a paren only if it would not outnumber opens.
        if close_count < open_count:
            current.append(")")
            backtrack(current, open_count, close_count + 1)
            current.pop()

    backtrack([], 0, 0)
    return result


if __name__ == "__main__":
    # n = 1: a single pair.
    assert generate_parentheses(1) == ["()"]

    # n = 2: the two valid arrangements.
    assert sorted(generate_parentheses(2)) == ["(())", "()()"]

    # n = 3: the classic example, all 5 combinations.
    assert sorted(generate_parentheses(3)) == [
        "((()))",
        "(()())",
        "(())()",
        "()(())",
        "()()()",
    ]

    # n = 4: 14 combinations (the 4th Catalan number).
    assert len(generate_parentheses(4)) == 14
    assert "(((())))" in generate_parentheses(4)
    assert "()()()()" in generate_parentheses(4)

    # Every generated string is balanced: never negative depth, ends at 0.
    for combo in generate_parentheses(5):
        depth = 0
        for ch in combo:
            depth += 1 if ch == "(" else -1
            assert depth >= 0
        assert depth == 0

    print("All Day 24 tests passed!")


# Pattern notes — backtracking (generate all valid combinations)
# ------------------------------------------------------------------
# What this problem teaches:
#   Build the answer incrementally, one choice at a time, and prune a
#   branch the moment it can no longer lead to a valid answer. Here the
#   pruning rule is local: never add ')' when closes would outnumber
#   opens, and never add '(' past n. No invalid string is ever built.
#
# How to recognize it next time:
#   The prompt asks for ALL valid combinations / permutations / subsets
#   subject to a constraint, and a partial answer can be checked for
#   validity before it is complete. If you can state a simple rule for
#   "this prefix is still salvageable", backtracking with that rule as
#   the guard is the answer. The same skeleton (choose -> recurse ->
#   undo) also solves Subsets, Permutations, Combination Sum, and the
#   N-Queens family — only the guard and the base case change.
#
# Interview tip:
#   Say the Catalan count out loud (C_n = (2n choose n) / (n+1)) and
#   note the two guards before writing code — interviewers want to see
#   the pruning logic, not just a brute-force filter of all 2^(2n)
#   strings. (This problem sits in NeetCode's Stack section, but the
#   technique is backtracking; the stack here is the recursion stack.)
