"""Day 4: binary search（二分查找）.

在一个升序列表中查找目标值，返回其下标，找不到返回 -1。
每次比较中间元素，把搜索区间缩小一半，时间复杂度 O(log n)。
"""


def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    for target in [7, 1, 13, 4]:
        print(f"{target}: {binary_search(data, target)}")


assert binary_search([1, 3, 5, 7, 9, 11, 13], 7) == 3
assert binary_search([1, 3, 5, 7, 9, 11, 13], 1) == 0
assert binary_search([1, 3, 5, 7, 9, 11, 13], 13) == 6
assert binary_search([1, 3, 5, 7, 9, 11, 13], 4) == -1
assert binary_search([], 5) == -1
assert binary_search([5], 5) == 0
assert binary_search([5], 6) == -1
