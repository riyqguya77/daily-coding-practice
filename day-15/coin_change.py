"""Day 15: Coin change (dynamic programming).

Given coin denominations and a target amount, find the fewest
coins needed to make the amount. Each coin can be used any
number of times. Returns -1 if the amount cannot be made.
"""


def min_coins(coins, amount):
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    print(min_coins([1, 2, 5], 11))  # 3 (5 + 5 + 1)
    assert min_coins([1, 2, 5], 11) == 3
    assert min_coins([2], 3) == -1
    assert min_coins([1], 0) == 0
    assert min_coins([1, 3, 4], 6) == 2  # greedy would give 3
    assert min_coins([2, 5, 10], 27) == 4
    print("all tests passed")
