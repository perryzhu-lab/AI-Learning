import threading
import time
from concurrent.futures import ThreadPoolExecutor

tasks = [
    ("用户A", 3),
    ("用户B", 1),
    ("用户C", 2),
    ("用户D", 4),
    ("用户E", 2),
]


def task(name, delay):
    print(f"{name}开始请求")
    time.sleep(delay)
    print(f"{name}请求完成")


def serial_run():
    print("========== 串行执行 ==========")
    start = time.perf_counter()
    for name, delay in tasks:
        task(name, delay)
    end = time.perf_counter()
    print(f"总耗时{end - start}")


def concurrent_run():
    print("========== 并发执行 ==========")
    thread_list = []
    start = time.perf_counter()
    for item in tasks:
        t = threading.Thread(target=task, args=item)
        thread_list.append(t)
    for t in thread_list:
        t.start()
    for t in thread_list:
        t.join()
    end = time.perf_counter()
    print(f"总耗时{end - start}")


def pool_run(max_workers: int) -> None:
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        for name, delay in tasks:
            pool.submit(task, name, delay)
    end = time.perf_counter()
    print(f"总耗时{end - start}")


if __name__ == "__main__":
    pool_run(1)
    pool_run(2)
    pool_run(3)
    pool_run(5)
