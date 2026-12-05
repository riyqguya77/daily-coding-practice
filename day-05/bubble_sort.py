"""Day 5: bubble sort（冒泡排序）.

反复遍历列表，比较相邻元素并把较大的往后交换，
每一轮把当前最大值“冒泡”到末尾，直到列表有序。
时间复杂度 O(n^2)，空间复杂度 O(1)（原地排序）。
"""


def bubble_sort(nums: list[int]) -> list[int]:
    arr = nums[:]
    n = len(arr)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    data = [5, 2, 9, 1, 7, 3]
    print(f"before: {data}")
    print(f"after:  {bubble_sort(data)}")


assert bubble_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
assert bubble_sort([]) == []
assert bubble_sort([1]) == [1]
assert bubble_sort([3, 2, 1]) == [1, 2, 3]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
assert bubble_sort([4, 4, 2, 2]) == [2, 2, 4, 4]
assert bubble_sort([-3, 0, -1, 5]) == [-3, -1, 0, 5]
