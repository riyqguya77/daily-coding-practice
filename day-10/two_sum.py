"""Day 10: two sum（哈希表：两数之和）.

给定整数列表和目标值，找出两个下标，使它们对应的数相加等于目标值。
一次遍历 + 哈希表：对每个数查 target - num 是否已出现过，
出现过就返回下标对，否则把当前数存入哈希表。时间 O(n)。
"""


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return (seen[need], i)
        seen[num] = i
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
    print(two_sum([1, 2, 3], 7))


assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([3, 3], 6) == (0, 1)
assert two_sum([1, 2, 3], 7) is None
assert two_sum([], 0) is None
assert two_sum([-1, -2, -3, -4], -6) == (1, 3)
