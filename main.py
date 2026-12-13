import random
import time

from normal import normal_multiply
from russian import russian_multiply
from karatsuba import karatsuba_multiply

for digits in [100, 500, 1000, 2000, 4000, 200000000]:
    random.seed(42)
    a = random.randrange(10 ** (digits - 1), 10 ** digits)
    b = random.randrange(10 ** (digits - 1), 10 ** digits)

    print(f"\n=== {digits} Digits ====")
    for name, fn in [
        ("normal       ", normal_multiply),
        ("russian      ", russian_multiply),
        ("karatsuba       ", karatsuba_multiply),

    ]:  
        start = time.perf_counter()
        ans = fn(a, b)
        ms = (time.perf_counter() - start) * 1000
        assert ans == a * b
        print(f"{name}: {ms:8.3f} ms")  