# Remembers the results of function calls. 
# If you call the function again with the same arguments, it returns the saved result instead of recalculating. 
# Great for expensive or recursive functions.


from functools import lru_cache
import time

@lru_cache(maxsize=100)  # Remember up to 100 results
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Without caching, fib(100) would take forever
# With caching, it's instant because it reuses results
start_1 = time.time()
print(fibonacci(100))  # 354224848179261915075
tt_1 = time.time() - start_1

start_2 = time.time()
print(fibonacci(100))
tt_2 = time.time() - start_2

print(f"Time saved : {(tt_1 - tt_2)*100/tt_1} %")
