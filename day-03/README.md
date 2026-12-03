# Day 3: 素数判断（Prime Check）

## 做法

- `is_prime(n)`：小于 2 的数不是素数；2 是素数；偶数（除 2 外）不是素数；
  其余只需用 3 开始的奇数试除到 `sqrt(n)`，有约数即不是素数。
- `primes_up_to(limit)`：用 `is_prime` 筛出 2 到 `limit` 之间的全部素数。

## 运行方法

```bash
python3 day-03/prime_check.py
```

输出自测通过信息和 50 以内的全部素数。
