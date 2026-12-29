import time


def io_task():
    real_start = time.perf_counter()
    cpu_start = time.process_time()
    time.sleep(3)
    real_end = time.perf_counter()
    cpu_end = time.process_time()

    print("IO任务")
    print(f"实际耗时:{real_end - real_start:.6f}秒")
    print(f"CPU耗时:{cpu_end - cpu_start:.6f}秒")


def cpu_task():
    real_start = time.perf_counter()
    cpu_start = time.process_time()
    ans = 0
    for i in range(9999999):
        ans += i**2
    real_end = time.perf_counter()
    cpu_end = time.process_time()

    print("CPU任务")
    print(f"实际耗时:{real_end - real_start:.6f}秒")
    print(f"CPU耗时:{cpu_end - cpu_start:.6f}秒")


if __name__ == "__main__":
    io_task()
    cpu_task()
