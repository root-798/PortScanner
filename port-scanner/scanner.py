"""TCP port checking: the engine of the scanner."""

import socket

import utils

DEFAULT_TIMEOUT = 1.0

def check_port(host, port, timeout = DEFAULT_TIMEOUT):
    """Try one TCP connection and classify the result."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(timeout)
            result = client.connect_ex((host, port))
        if result == 0:
            return utils.OPEN
        if result in (10013,13,1):
            return utils.BLOCKED
        return utils.CLOSED
    except TimeoutError:
        return utils.NO_RESPONSE
    except PermissionError:
        return utils.BLOCKED
    except OSError:
        return utils.ERROR
    

def scan_ports(host, ports, timeout = DEFAULT_TIMEOUT):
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
   
