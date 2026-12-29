import threading
import multiprocessing
import time
def task():
    for i in range(5000000):
        pass
if __name__ == "__main__":
    start = time.time()
    t1 = threading.Thread(target=task)
    t2 = threading.Thread(target=task)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    thread_time = time.time() - start
    print("Thread Time:", thread_time)
    start = time.time()
    p1 = multiprocessing.Process(target=task)
    p2 = multiprocessing.Process(target=task)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    process_time = time.time() - start
    print("Process Time:", process_time)
