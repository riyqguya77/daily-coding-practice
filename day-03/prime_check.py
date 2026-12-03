"""Day 3: prime check（素数判断）.

判断一个整数是否为素数：大于 1 且只有 1 和自身两个正约数。
做法：排除小于 2 的数和偶数后，只需试除到 sqrt(n) 的奇数即可。
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(25) is False
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    print("All tests passed.")
    print("Primes up to 50:", primes_up_to(50))
