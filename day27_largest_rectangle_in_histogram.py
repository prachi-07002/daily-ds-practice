"""
Day 27 — 2026-12-24
NeetCode 150 — Stack
Problem: Largest Rectangle in Histogram (LeetCode 84)

Problem statement:
Given an array of integers `heights` representing the histogram's
bar heights, where the width of each bar is 1, return the area of
the largest rectangle in the histogram.

Example 1:
    Input: heights = [2, 1, 5, 6, 2, 3]
    Output: 10

Example 2:
    Input: heights = [2, 4]
    Output: 4

Constraints:
    1 <= heights.length <= 10**5
    0 <= heights[i] <= 10**4

Solution approach:
    For each bar, the biggest rectangle that uses that bar as its
    shortest side stretches left and right until it hits a shorter
    bar. So for every bar we need its nearest shorter bar on each
    side — and a monotonic increasing stack finds both in one pass.

    Scan left to right, keeping a stack of bars in increasing
    height. When the current bar is shorter than the bar on top of
    the stack, that top bar can stretch no further right: the
    current bar is its right boundary, and whatever is now below
    it on the stack is its left boundary. Its width is
    right - left - 1 and its area is height * width. Pop and
    score it, then keep going. A zero-height bar at the end flushes
    out any bars still on the stack.

Complexity:
    Time:  O(n) — each bar is pushed and popped at most once.
    Space: O(n) for the stack.
"""


def largest_rectangle_area(heights: list[int]) -> int:
    """Return the area of the largest rectangle in the histogram."""
    # Stack holds (index, height) pairs in increasing height order.
    stack: list[tuple[int, int]] = []
    max_area = 0

    for i, h in enumerate(heights + [0]):  # trailing 0 flushes the stack
        # The current bar is shorter than the stack top, so the top
        # bar's rectangle ends here on the right.
        while stack and stack[-1][1] > h:
            index, height = stack.pop()
            # The new stack top is the nearest shorter bar on the
            # left (or -1 if there is none, i.e. the edge).
            left = stack[-1][0] if stack else -1
            width = i - left - 1
            max_area = max(max_area, height * width)
        stack.append((i, h))

    return max_area


if __name__ == "__main__":
    # The classic example from the statement.
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10

    # Two bars: the taller bar alone beats the pair.
    assert largest_rectangle_area([2, 4]) == 4

    # A single bar is its own rectangle.
    assert largest_rectangle_area([5]) == 5

    # All equal heights: the whole histogram is one rectangle.
    assert largest_rectangle_area([3, 3, 3, 3]) == 12

    # Strictly increasing: the last bar's rectangle is widest.
    assert largest_rectangle_area([1, 2, 3, 4, 5]) == 9

    # Strictly decreasing: the first bar spans the whole width.
    assert largest_rectangle_area([5, 4, 3, 2, 1]) == 9

    # All zeros: no area at all.
    assert largest_rectangle_area([0, 0, 0]) == 0

    # A tall bar in the middle of short ones.
    assert largest_rectangle_area([2, 1, 2]) == 3

    # The tallest bar is trapped between shorter neighbours.
    assert largest_rectangle_area([6, 2, 5, 4, 5, 1, 6]) == 12

    print("All Day 27 tests passed!")


# Pattern notes — monotonic stack (nearest shorter bar)
# ------------------------------------------------------------------
# What this problem teaches:
#   The stack keeps candidate bars in increasing height, so the
#   moment a shorter bar arrives, every taller bar on the stack
#   has found its right boundary. The bar now underneath it is
#   its left boundary. That pair of boundaries is exactly the
#   widest rectangle that bar can be the shortest side of — the
#   same "nearest smaller element" idea as Daily Temperatures
#   (Day 25), except here a bar needs the nearest smaller bar on
#   BOTH sides, and the stack gives both for free.
#
# How to recognize it next time:
#   The prompt asks for the biggest area / widest span limited
#   by the shortest element in it. Reach for an increasing
#   monotonic stack, pop while the stack top is taller than the
#   current bar, and score each popped bar with
#   width = right - left - 1. The trailing sentinel (here a 0)
#   is the trick that makes sure no bar is left unscored.
#
# Interview tip:
#   Say the invariant before coding: "the stack is always
#   increasing, so the top is the shortest bar seen so far that
#   hasn't found its right edge yet." Then the width formula
#   follows: the popped bar stretches from just after the new
#   stack top to just before the current bar. Watch the off-by-
#   one — width is i - left - 1, not i - left — and remember
#   equal heights must NOT be popped (use > , not >=), or two
#   equal bars would steal each other's width.
