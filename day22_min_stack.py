"""
Day 22 — 2026-11-14
NeetCode 150 — Stack
Problem: Min Stack (LeetCode 155)

Problem statement:
Design a stack that supports push, pop, top, and retrieving the
minimum element in constant time.

Implement the MinStack class:
  - MinStack() initializes the stack object.
  - void push(int val) pushes the element val onto the stack.
  - void pop() removes the element on the top of the stack.
  - int top() gets the top element of the stack.
  - int getMin() retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each
function.

Example:
    MinStack() -> push(-2), push(0), push(-3)
    getMin() -> -3
    pop()
    top()    -> 0
    getMin() -> -2

Constraints: -2^31 <= val <= 2^31 - 1. pop, top and getMin will be
called on non-empty stacks. At most 3 * 10^4 calls will be made.
"""

from typing import List, Tuple


class MinStack:
    def __init__(self):
        """
        Two stacks in lockstep.

        The main stack holds the values. The min stack holds, at each
        depth, the minimum of everything pushed so far — so its top is
        always the current minimum. Pushing a value pushes
        min(val, previous min) alongside it, which keeps getMin() O(1)
        and makes pop() trivial: both stacks pop together, and the
        min stack's new top is automatically the minimum of what
        remains.

        Time:  O(1) for push, pop, top and getMin.
        Space: O(n) — the min stack mirrors the main stack.
        """
        self.stack: List[int] = []
        self.min_stack: List[int] = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val, self.min_stack[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    # LeetCode example.
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2

    # Minimum updates as values come and go.
    ms2 = MinStack()
    ms2.push(5)
    assert ms2.getMin() == 5
    ms2.push(3)
    assert ms2.getMin() == 3
    ms2.push(7)
    assert ms2.getMin() == 3
    ms2.push(1)
    assert ms2.getMin() == 1
    ms2.pop()
    assert ms2.getMin() == 3
    ms2.pop()
    assert ms2.getMin() == 3
    assert ms2.top() == 3

    # Duplicate minimums: popping one copy must not lose the min.
    ms3 = MinStack()
    ms3.push(2)
    ms3.push(2)
    ms3.push(1)
    ms3.push(1)
    assert ms3.getMin() == 1
    ms3.pop()
    assert ms3.getMin() == 1
    ms3.pop()
    assert ms3.getMin() == 2
    ms3.pop()
    assert ms3.getMin() == 2
    assert ms3.top() == 2

    # Single element, and negative values.
    ms4 = MinStack()
    ms4.push(-10)
    assert ms4.top() == -10
    assert ms4.getMin() == -10
    ms4.push(10)
    assert ms4.getMin() == -10
    ms4.pop()
    assert ms4.getMin() == -10

    # Decreasing pushes, then popping back up.
    ms5 = MinStack()
    for v in (4, 3, 2, 1):
        ms5.push(v)
    assert ms5.getMin() == 1
    ms5.pop()
    assert ms5.getMin() == 2
    ms5.pop()
    assert ms5.getMin() == 3

    print("All Day 22 tests passed!")


# ---------------------------------------------------------------------------
# Pattern notes
# ---------------------------------------------------------------------------
# Pattern: auxiliary stack tracking a running extreme.
#
# What it teaches:
#   A plain stack cannot answer "what is the minimum?" in O(1) — you
#   would have to scan it. Keeping a second stack in lockstep, where
#   each entry is the minimum of everything below it, turns the
#   question into a single peek at the top. The key insight is that
#   the minimum only ever changes when you push a new low or pop the
#   current low, and the paired stack remembers the previous low for
#   exactly that moment.
#
# How to recognize it next time:
#   - "Get the min/max in O(1)" on a stack or queue -> keep a second
#     structure holding the running extreme at each depth.
#   - Duplicate minimums are the trap: store the min at *every*
#     depth (not only when a new low appears), so popping one copy
#     of the minimum leaves the other copy's min intact.
#   - The same trick generalises: a max stack, a min queue (two
#     stacks), or a monotonic stack for "next smaller element".
#
# Next up: Stack — Evaluate Reverse Polish Notation (LeetCode 150).
