
```
def perfect_squares(limit):
  n = 1  while n <= limit:
 yield n * n  n += 1 squares_gen = perfect_squares(upper_limit) sum_gen = sum(squares_gen) assert sum_gen == sum_list == 333333833333500000
```

The perfect_squares function is a generator function. By calling this function with upper_limit, we’re creating a generator named squares_gen.

The most significant feature to observe is the yield keyword, which is the hallmark of a generator function. Whenever the operation executes to the yield line, it provides the item n * n. The coolest thing about a generator is the fact that it remembers which item it should yield next.