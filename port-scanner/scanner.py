"""TCP port checking: the engine of the scanner."""
import logging
import queue
import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import utils

log = logging.getLogger("portscanner")

def check_port(host, port, timeout = utils.DEFAULT_TIMEOUT):
    """Try one TCP connection and classify the result."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            result = client.connect_ex((host, port))
        if result == 0:
            status =  utils.OPEN
        elif result in (10013,13,1):
            status = utils.BLOCKED
        else:
            status = utils.CLOSED
    
    except TimeoutError:
        status = utils.NO_RESPONSE
    except PermissionError:
        status = utils.BLOCKED
    except OSError:
        status = utils.ERROR

    log.debug("check_port %s:%s -> %s", host, port, status)
    return status

def scan_ports(host, ports, timeout = utils.DEFAULT_TIMEOUT, max_workers=50, progress=None):
    """Scan ports with a bounded thread pool.Sorted (port, status) tuples back."""
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        """No lock is needed: only the main thread collects and modifies results."""
        futures = {}
        for port in ports:
            futures[pool.submit(check_port, host, port, timeout)] = port

        total = len(futures)
        done = 0
        for future in as_completed(futures):
            results.append((futures[future],future.result()))
            done +=1

            if progress is not None:
                progress(done, total)

    results.sort()
    return results

def scan_ports_threads(host, ports, timeout=utils.DEFAULT_TIMEOUT):
    """One thread per port, results guarded by a lock."""
    results = []
    lock = threading.Lock()

    def check_and_record(port):
        status = check_port(host, port, timeout)
        with lock:
            results.append((port, status))

    threads = [threading.Thread(target=check_and_record, args=(port,))
                for port in ports]

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    results.sort()
    return results

# def _check_and_record(host, port, timeout, results):
#     status = check_port(host, port, timeout)
#     results.append((port, status))

def scan_ports_threads_queue(host, ports, timeout=utils.DEFAULT_TIMEOUT):
    """One thread per port, results handed over a thread-safe queue."""
    answers = queue.Queue()

    def check_and_record(port):
        answers.put((port, check_port(host, port, timeout)))

    threads = [threading.Thread(target=check_and_record, args=(port,))
                for port in ports]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    results = []
    while not answers.empty():
        results.append(answers.get())
    results.sort()
    return results

if __name__ == "__main__":
   
    quiet_host = "10.255.255.1"   # inside your own lab range - drops packets, perfect for measuring timeouts
    quiet_ports = list(range(21, 121))   # 100 silent doors
    
    crew = 50
    start = time.perf_counter()
    scan_ports(quiet_host, quiet_ports, timeout=0.5, max_workers=crew)
    seconds = time.perf_counter() - start
    print(f"max_workers={crew:>3}: {seconds:6.2f}s")

