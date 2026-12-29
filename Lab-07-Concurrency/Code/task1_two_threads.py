import threading
def thread_a():
    for i in range(5):
        print("Hello from A")
def thread_b():
    for i in range(5):
        print("Hello from B")
t1 = threading.Thread(target=thread_a)
t2 = threading.Thread(target=thread_b)
t1.start()
t2.start()
t1.join()
t2.join()
print("Both threads completed")
