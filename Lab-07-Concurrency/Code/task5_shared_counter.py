import threading
import multiprocessing
counter = 0
def increment():
    global counter
    for i in range(100000):
        counter += 1
def process_increment(counter):
    for i in range(100000):
        with counter.get_lock():
            counter.value += 1
if __name__ == "__main__":
    counter = 0
    t1 = threading.Thread(target=increment)
    t2 = threading.Thread(target=increment)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Thread Counter:", counter)
    shared_counter = multiprocessing.Value('i', 0)
    p1 = multiprocessing.Process(
        target=process_increment, args=(shared_counter,)
    )
    p2 = multiprocessing.Process(
        target=process_increment, args=(shared_counter,)
    )
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Process Counter:", shared_counter.value)
