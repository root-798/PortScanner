"""TCP port checking: the engine of the scanner."""

import logging
import socket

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

if __name__ == "__main__":
   demo_ports = [21, 22, 80, 443, 8000]

   for port, status in scan_ports("127.0.0.1", demo_ports):
       print(f"Port {port}: {status}")
   
