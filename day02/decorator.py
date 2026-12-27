import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            end = time.perf_counter()
            print(f"{func.__name__}执行耗时{end - start:.3f}秒")

    return wrapper


@timer
def add(a, b):
    time.sleep(1)
    return a + b


@timer
def error():
    time.sleep(1)
    raise ValueError("测试异常")


if __name__ == "__main__":
    
    print(add(3, 5))

    try:
        error()
    except ValueError:
        print("捕获异常")
