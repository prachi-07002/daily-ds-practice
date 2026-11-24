"""
Day 23 — 2026-11-23
NeetCode 150 — Stack
Problem: Evaluate Reverse Polish Notation (LeetCode 150)

Problem statement:
You are given an array of strings `tokens` that represents an
arithmetic expression in Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the
value of the expression.

Note that:
  - The valid operators are '+', '-', '*', and '/'.
  - Each operand may be an integer or another expression.
  - The division between two integers always truncates toward zero.
  - There will not be any division by zero.
  - The input represents a valid arithmetic expression in RPN.
  - The answer and all intermediate calculations can be
    represented in a 32-bit integer.

Example 1:
    tokens = ["2", "1", "+", "3", "*"]  ->  9
    ((2 + 1) * 3) = 9

Example 2:
    tokens = ["4", "13", "5", "/", "+"]  ->  6
    (4 + (13 / 5)) = 6

Example 3:
    tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*",
              "17", "+", "5", "+"]  ->  22

Constraints: 1 <= tokens.length <= 10^4.
Tokens are either an operator or an integer in [-200, 200].
"""

from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        """
        A stack holds operands; an operator pops its two operands,
        applies itself, and pushes the result back.

        Order matters for '-' and '/': the first pop is the right
        operand, the second pop is the left operand.

        Division truncates toward zero, which Python's // does NOT
        do for negatives (-7 // 2 == -4, but the answer is -3).
        int(a / b) truncates toward zero; for the given constraints
        the float round-trip is exact.

        Time:  O(n) — each token is pushed and popped once.
        Space: O(n) — the operand stack in the worst case.
        """
        stack: List[int] = []
        operators = {"+", "-", "*", "/"}
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
                continue
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:  # "/"
                stack.append(int(left / right))
        return stack[-1]


if __name__ == "__main__":
    sol = Solution()

    # LeetCode examples.
    assert sol.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert sol.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert sol.evalRPN(["10", "6", "9", "3", "+", "-11", "*",
                        "/", "*", "17", "+", "5", "+"]) == 22

    # Single operand, no operators at all.
    assert sol.evalRPN(["42"]) == 42
    assert sol.evalRPN(["-7"]) == -7

    # Subtraction and division are order-sensitive: the first pop
    # is the right operand.
    assert sol.evalRPN(["5", "3", "-"]) == 2
    assert sol.evalRPN(["3", "5", "-"]) == -2
    assert sol.evalRPN(["8", "2", "/"]) == 4
    assert sol.evalRPN(["2", "8", "/"]) == 0

    # Division truncates toward zero, not toward -infinity.
    # -7 / 2 is -3 (truncated), not -4 (floored).
    assert sol.evalRPN(["-7", "2", "/"]) == -3
    assert sol.evalRPN(["7", "-2", "/"]) == -3
    assert sol.evalRPN(["-7", "-2", "/"]) == 3

    # Negative operands and a longer chain.
    assert sol.evalRPN(["4", "-3", "*"]) == -12
    assert sol.evalRPN(["3", "4", "+", "2", "*", "7", "/"]) == 2

    print("All Day 23 tests passed!")


# ---------------------------------------------------------------------------
# Pattern notes
# ---------------------------------------------------------------------------
# Pattern: a stack evaluates postfix expressions.
#
# What it teaches:
#   In Reverse Polish Notation there are no parentheses and no
#   precedence rules to remember — the order of the tokens *is* the
#   order of evaluation. Whenever you see an operator, its two
#   operands are simply the top two values on the stack, so the
#   whole expression reduces to push numbers, apply operators.
#   That is the same stack discipline as Valid Parentheses (Day 21):
#   the stack remembers what is still waiting to be resolved.
#
# How to recognize it next time:
#   - Postfix / RPN input -> stack, push operands, apply operators.
#   - For '-' and '/', pop order is the trap: first pop is the
#     right operand, second pop is the left.
#   - Division truncates toward zero in LeetCode (and in C/Java),
#     but Python's // floors — int(a / b) is the fix for negatives.
#   - The same idea runs in reverse for infix: the shunting-yard
#     algorithm uses a stack to turn infix into postfix.
#
# Next up: Stack — Generate Parentheses (LeetCode 22).
