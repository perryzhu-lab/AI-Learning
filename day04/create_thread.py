import os
import threading
import time


def task():
    print(os.getpid())
    print(threading.get_ident())
    print(threading.current_thread().name)
    time.sleep(3)
    print("工作线程执行结束")


if __name__ == "__main__":
    print(os.getpid())
    print(threading.get_ident())
    print(threading.current_thread().name)
    t = threading.Thread(target=task)
    t.start()
    t.join()
    print("主线程继续执行")
