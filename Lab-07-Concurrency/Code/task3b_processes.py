import multiprocessing
def process1():
    for i in range(1, 11):
        print(i)
def process2():
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print(letter)
if __name__ == "__main__":
    p1 = multiprocessing.Process(target=process1)
    p2 = multiprocessing.Process(target=process2)
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("Both processes completed")
