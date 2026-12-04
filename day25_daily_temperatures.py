"""
Day 25 — 2026-12-04
NeetCode 150 — Stack
Problem: Daily Temperatures (LeetCode 739)

Problem statement:
Given an array of integers temperatures representing the daily
temperatures, return an array answer such that answer[i] is the
number of days you have to wait after the i-th day to get a warmer
temperature. If there is no future day for which this is possible,
keep answer[i] == 0 instead.

Example 1:
    Input: temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
    Output: [1, 1, 4, 2, 1, 1, 0, 0]

Example 2:
    Input: temperatures = [30, 40, 50, 60]
    Output: [1, 1, 1, 0]

Example 3:
    Input: temperatures = [30, 60, 90]
    Output: [1, 1, 0]

Constraints:
    1 <= temperatures.length <= 10**5
    30 <= temperatures[i] <= 100

Solution approach:
    Monotonic decreasing stack. Scan from right to left, keeping a
    stack of indices whose temperatures are strictly decreasing
    (each one is warmer than the ones after it on the stack).
    For day i, pop every index whose temperature is <=
    temperatures[i] — those days are not warmer, so they can never
    be the answer for i or for any earlier day either. If the stack
    is then non-empty, its top is the next warmer day, and the wait
    is top - i. Otherwise no warmer day exists, so the answer is 0.
    Finally push i, so earlier (colder) days can see it.

Complexity:
    Time:  O(n) — each index is pushed once and popped at most once.
    Space: O(n) for the stack in the worst case (strictly
           decreasing temperatures).
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return, for each day, how many days until a warmer temperature."""
    n = len(temperatures)
    answer = [0] * n
    stack: list[int] = []  # indices, temperatures strictly decreasing

    for i in range(n - 1, -1, -1):
        # Discard days that are not warmer than today.
        while stack and temperatures[stack[-1]] <= temperatures[i]:
            stack.pop()
        # The top of the stack, if any, is the next warmer day.
        if stack:
            answer[i] = stack[-1] - i
        stack.append(i)

    return answer


if __name__ == "__main__":
    # The classic example from the statement.
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1, 1, 4, 2, 1, 1, 0, 0,
    ]

    # Strictly increasing: every day waits exactly one day.
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]

    # Strictly decreasing: nobody ever gets warmer.
    assert daily_temperatures([90, 60, 30]) == [0, 0, 0]

    # Single day: no future day at all.
    assert daily_temperatures([50]) == [0]

    # Equal temperatures do not count as warmer.
    assert daily_temperatures([70, 70, 71]) == [2, 1, 0]
    assert daily_temperatures([70, 70, 70]) == [0, 0, 0]

    # A far-away warmer day still counts, even past colder days.
    assert daily_temperatures([55, 50, 45, 60]) == [3, 2, 1, 0]

    print("All Day 25 tests passed!")


# Pattern notes — monotonic stack (next greater element)
# ------------------------------------------------------------------
# What this problem teaches:
#   When each element needs its "next greater" neighbour, keep a
#   stack of candidates in decreasing order and throw away any
#   candidate that the current element beats. A popped element can
#   never be the answer for anything earlier, because the current
#   element is both nearer and warmer — so each element is popped
#   at most once, and the whole scan stays linear.
#
# How to recognize it next time:
#   The prompt asks for the next greater / smaller element, the
#   nearest warmer / colder day, or the span until a price rises —
#   especially "how many steps until ...". If a brute force would
#   scan forward from each element, try a monotonic stack instead:
#   scan once, keep the stack ordered, and pop what the current
#   element dominates. The same skeleton solves Next Greater
#   Element, Stock Span, Largest Rectangle in Histogram (coming
#   up in this section), and Sliding Window Maximum's monotonic
#   deque cousin from Day 20.
#
# Interview tip:
#   Say the invariant out loud before coding: "the stack holds
#   indices with strictly decreasing temperatures, so the top is
#   always the nearest warmer day seen so far." Then note the
#   <= in the pop condition — equal temperatures are NOT warmer,
#   so they must be popped too. That one character is the usual
#   slip on this problem.
