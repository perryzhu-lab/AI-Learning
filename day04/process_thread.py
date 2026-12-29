import os
import threading
import time


def task1():
    print(os.getpid())  # 进程 ID
    print(threading.get_ident())  # 线程标识符
    print(threading.current_thread().name)  # 线程名称


def task2():
    print(os.getpid())  # 进程 ID
    print(threading.get_ident())  # 线程标识符
    print(threading.current_thread().name)  # 线程名称


if __name__ == "__main__":
    task1()
    task2()
    # time.sleep(20)
