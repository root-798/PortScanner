"""Shared data and helpers for the port scanner."""

import time

OPEN = "open"
CLOSED = "closed"
NO_RESPONSE = "no-response"
BLOCKED = "blocked"
ERROR = "error"
DEFAULT_TIMEOUT = 2.0

WELL_KNOWN_PORTS ={
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
}


def service_name(port):
    """Return the common service for a port, or "unknown"."""
    return WELL_KNOWN_PORTS.get(port, "unknown")

def parse_ports(text):
    """Turn "22, 80, 443" into a sorted list of port numbers."""

    ports =[]
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        port = int(chunk)
        if not 1 <= port <= 65535:
            raise ValueError(f"port {port} is out of range (1-65535)")
        ports.append(port)

    if not ports:
        raise ValueError("no ports given")
    return sorted(set(ports))

class Stopwatch:
    """Tiny timer: start it, stop it, read the seconds."""
    
    def __init__(self):
       self.start = 0.0
       self.elapsed = 0.0
       
    def begin(self):
       self.start = time.perf_counter()
       
    def stop(self):
       self.elapsed = time.perf_counter() - self.start
       return self.elapsed
   