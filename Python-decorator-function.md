```
import random 
import time 
def logging_time(func):
  def logger(*args, **kwargs):
    print(f"--- {func.__name__} starts")  
    start_t = time.time()  
    value_returned = func(*args, **kwargs)  
    end_t = time.time()  
    print(f"*** {func.__name__} ends; used time: {end_t - start_t:.2f} s")  
    return value_returned  
  return logger 

@logging_time 
def example_func2():
  random_delay = random.randint(3, 5) * 0.1  
  time.sleep(random_delay) 

example_func2() # output the following two lines:
--- example_func2 starts *** example_func2 ends; used time: 0.40 s
```