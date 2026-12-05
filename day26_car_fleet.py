"""
Day 26 — 2026-12-05
NeetCode 150 — Stack
Problem: Car Fleet (LeetCode 853)

Problem statement:
There are n cars going to the same destination, `target` miles away.
You are given two arrays, `position` and `speed`, where
position[i] is the starting position of the i-th car and speed[i]
is its speed in miles per hour. A car can never pass the car
directly in front of it; instead it slows down and forms a fleet
with that car, travelling at the slower car's speed. A fleet is a
group of cars travelling together at the same speed. Return the
number of car fleets that arrive at the destination.

Example 1:
    Input: target = 12, position = [10, 8, 0, 5, 3],
           speed = [2, 4, 1, 1, 3]
    Output: 3

Example 2:
    Input: target = 10, position = [3], speed = [3]
    Output: 1

Example 3:
    Input: target = 100, position = [0, 2, 4], speed = [4, 2, 1]
    Output: 1

Constraints:
    n == position.length == speed.length
    1 <= n <= 10**5
    0 < target <= 10**6
    0 <= position[i] < target
    All the values of position are unique.
    0 < speed[i] <= 10**6

Solution approach:
    Work out each car's arrival time if it drove alone:
    time = (target - position) / speed. Then look at the cars in
    order of starting position, nearest the target first. Keep the
    slowest (largest) arrival time seen so far — that is the fleet
    directly ahead. A car joins that fleet exactly when its own
    arrival time is <= the fleet's time: it would catch up before
    the target and then be stuck behind it. If its time is larger,
    it can never catch the fleet ahead, so it starts a new fleet
    and becomes the new slowest time to beat. Counting how many
    times a new slowest time appears gives the fleet count.

Complexity:
    Time:  O(n log n) — dominated by sorting the cars by position.
    Space: O(n) for the paired (position, time) list.
"""


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    """Return the number of car fleets that arrive at the target."""
    # Pair each car with its solo arrival time, nearest target first.
    cars = sorted(
        ((p, (target - p) / s) for p, s in zip(position, speed)),
        reverse=True,
    )
    fleets = 0
    slowest_time = 0.0  # arrival time of the fleet directly ahead
    for _, time in cars:
        # A larger time means this car can never catch the fleet
        # ahead, so it starts a new fleet of its own.
        if time > slowest_time:
            fleets += 1
            slowest_time = time
        # Otherwise it catches up and joins the fleet ahead.
    return fleets


if __name__ == "__main__":
    # The classic example from the statement.
    assert car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3

    # A single car is a fleet of one.
    assert car_fleet(10, [3], [3]) == 1

    # The fastest car starts furthest back and catches everyone.
    assert car_fleet(100, [0, 2, 4], [4, 2, 1]) == 1

    # Equal arrival times: the rear car catches up exactly at target.
    assert car_fleet(10, [0, 5], [2, 1]) == 1

    # Nobody catches anyone: every car is its own fleet.
    assert car_fleet(10, [0, 2, 4], [1, 1, 1]) == 3

    # Two cars, the rear one slower: two fleets.
    assert car_fleet(10, [6, 8], [3, 2]) == 2

    # A chain: the middle car joins the front fleet, the rear car
    # is too slow to catch either, so two fleets in total.
    assert car_fleet(20, [0, 10, 15], [2, 2, 1]) == 2

    print("All Day 26 tests passed!")


# Pattern notes — monotonic stack (arrival times)
# ------------------------------------------------------------------
# What this problem teaches:
#   Sorting by position turns a "who catches whom" question into a
#   one-pass scan over arrival times. Once the cars are ordered
#   nearest-first, only the largest time seen so far matters: it is
#   the fleet ahead, and any car with a smaller-or-equal time is
#   swallowed by it. This is the same skeleton as Daily
#   Temperatures (Day 25), where only the top of the stack
#   mattered — here the "stack" is just one number, the slowest
#   time so far, because fleets only ever merge forward.
#
# How to recognize it next time:
#   The prompt has things moving toward a shared finish line (or
#   a shared threshold) and asks how many groups arrive. Compute
#   each item's solo finish time, sort by starting order, and scan
#   keeping the extreme time seen so far. A new extreme starts a
#   new group; anything inside the extreme joins the group ahead.
#   The same idea shows up in "how many groups form" and
#   "who gets blocked by whom" problems.
#
# Interview tip:
#   Say the rule before coding: "a car joins the fleet ahead
#   exactly when its arrival time is less than or equal to the
#   fleet's time." The <= is the whole problem — a car that
#   arrives at exactly the same time still counts as caught up,
#   so it joins rather than starting a new fleet. And use float
#   division (or compare cross-multiplied fractions) rather than
#   integer division, or two cars with times 5.5 and 5.6 would
#   look identical.
