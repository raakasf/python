from functools import lru_cache
@lru_cache(maxsize=2)
def fib(n): return n if n<= 1 else fib(n-1)+ fib(n-2)
print(fib(10))
print(fib.cache_info())
