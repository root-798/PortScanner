"""TCP port checking: the engine of the scanner."""

import logging
import socket
import threading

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

def scan_ports(host, ports, timeout = utils.DEFAULT_TIMEOUT):
    """Check every port. Returns a list of (port, status) tuples."""
    results = []
    for port in ports:
        status = check_port(host, port, timeout)
        results.append((port, status))
    return results

def scan_ports_threads(host, ports, timeout=utils.DEFAULT_TIMEOUT):
    """One thread per port - naive, but honest about the idea."""
    results = []
    threads = []

    for port in ports:
        thread = threading.Thread(target=_check_and_record, args=(host, port, timeout, results))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    results.sort()
    return results

def _check_and_record(host, port, timeout, results):
    status = check_port(host, port, timeout)
    results.append((port, status))

if __name__ == "__main__":
   import time
   
   quiet_host = "10.255.255.1"   # inside your own lab range - drops packets, perfect for measuring timeouts
   quiet_ports = list(range(21, 81))   # 60 doors, all silent

   start = time.perf_counter()
   scan_ports(quiet_host, quiet_ports, timeout=0.5)
   serial_seconds = time.perf_counter() - start

   start = time.perf_counter()
   scan_ports_threads(quiet_host, quiet_ports, timeout=0.5)
   threaded_seconds = time.perf_counter() - start

   print(f"serial: {serial_seconds:6.2f}s")
   print(f"threads: {threaded_seconds:6.2f}s")

