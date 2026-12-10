"""Reproduce the lost-update race, then fix it with a Lock."""

import threading

ROUNDS = 100_000
THREADS = 10

def unsafe_counter():
    counter = 0

    def add_many():
        nonlocal counter
        for _ in range(ROUNDS):
            counter = counter + 1   # read, add, write - three steps

    threads = [threading.Thread(target=add_many) for _ in range(THREADS)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return counter

def safe_counter():
    counter = 0
    lock = threading.Lock()

    def add_many():
        nonlocal counter
        for _ in range(ROUNDS):
            with lock:
                counter = counter +1   # all three steps inside the baton
    threads = [threading.Thread(target=add_many) for _ in range(THREADS)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return counter

if __name__ == "__main__":
    expected = THREADS * ROUNDS
    print(f"expected:  {expected}")
    print(f"unsafe:    {unsafe_counter()}")
    print(f"with lock: {safe_counter()}")
