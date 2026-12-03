"""Shared data and helpers for the port scanner."""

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

import time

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
   