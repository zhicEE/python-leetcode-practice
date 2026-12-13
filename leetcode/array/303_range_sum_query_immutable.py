# LeetCode 303 - Range Sum Query - Immutable
# https://leetcode.com/problems/range-sum-query-immutable/
"""
Difficulty:
Easy

Pattern:
Direct Range Traversal (NumArrayBruteForce)

Key idea:
- Store a reference to the input array during initialization.
- For each query, visit every index from left through right, inclusive.
- Accumulate the values and return the total.

Complexity:
Initialization: O(1) time and O(1) extra space; the array is not copied.
Each query: O(right - left + 1) time, O(n) in the worst case.
Extra space per query: O(1).
"""


class NumArrayBruteForce:
    def __init__(self, nums: list[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        total = 0

        for i in range(left, right + 1):
            total += self.nums[i]

        return total


class NumArray:
    """Prefix Sum approach for repeated queries on an unchanged array.

    prefix[i] stores the sum of the first i elements; prefix[0] is 0.
    Inclusive range [left, right]: prefix[right + 1] - prefix[left].
    Initialization: O(n) time.
    Each query: O(1) time and O(1) additional working space.
    Total extra space: O(n) for the n + 1 stored prefix sums.
    """

    def __init__(self, nums: list[int]):
        self.prefix = [0]

        for num in nums:
            next_sum = self.prefix[-1] + num
            self.prefix.append(next_sum)

    def sumRange(self, left: int, right: int) -> int:
        total = self.prefix[right + 1] - self.prefix[left]

        return total


# 2026-10-01 Initial Attempt
# Key mistakes: Excluded the right endpoint; summed prefix entries instead of subtracting two values; confused local prefix with self.prefix; reused the class name; omitted stored prefix sums from total extra space.


# 2026-12-13 Review
# Key mistakes: Summed prefix entries instead of subtracting them, used
# an off-by-one loop bound, mixed up assignment and equality, and confused
# local variables with instance attributes. Completed with hints.
class NumArrayReview:
    """Inclusive prefix sums for repeated queries on an unchanged array.

    P[i] includes nums[i]. Subtract P[left - 1] from P[right] when
    left > 0. For left == 0, P[right] already covers the full range.
    Construction takes O(n) time and space. Each query takes O(1) time
    and O(1) extra space. A single short query can use direct traversal.
    """

    def __init__(self, nums: list[int]):
        self.P = []
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            self.P.append(total)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.P[right]
        else:
            return self.P[right] - self.P[left - 1]


if __name__ == "__main__":
    obj = NumArrayReview([4, -2, 0, 5, -3])
    for left, right, expected in [
        (0, 0, 4),
        (1, 3, 3),
        (0, 4, 4),
        (4, 4, -3),
        (1, 2, -2),
    ]:
        assert obj.sumRange(left, right) == expected

    a = NumArrayReview([3, 5, 2])
    b = NumArrayReview([-7])
    assert a.P == [3, 8, 10]
    assert b.P == [-7]
    assert a.sumRange(1, 2) == 7
    assert b.sumRange(0, 0) == -7
    assert a.P is not b.P
    print("All 10 checks passed.")
