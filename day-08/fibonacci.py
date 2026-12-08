"""Day 8: fibonacci（递归：斐波那契数列）.

斐波那契数列：F(0) = 0，F(1) = 1，F(n) = F(n-1) + F(n-2)。
朴素递归会重复计算大量子问题，用 lru_cache 记忆化后每次只算一次。
"""


from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_sequence(count: int) -> list[int]:
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    print(fibonacci_sequence(10))
    print(f"F(30) = {fibonacci(30)}")


assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(2) == 1
assert fibonacci(10) == 55
assert fibonacci(20) == 6765
assert fibonacci_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
assert fibonacci_sequence(0) == []
try:
    fibonacci(-1)
except ValueError:
    pass
else:
    raise AssertionError("negative n should raise ValueError")
