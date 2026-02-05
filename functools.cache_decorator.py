# Same as lru_cache but simpler and with no limit on how many results to remember. Added in Python 3.9.

from functools import cache

@cache
def expensive_calculation(x, y):
    print(f"Actually calculating {x} + {y}...")
    return x + y

print(expensive_calculation(5, 3))  # Prints "Actually calculating..." then 8
print(expensive_calculation(5, 3))  # Just prints 8 (no calculation message)
print(expensive_calculation(5, 3))  # Just prints 8 again
