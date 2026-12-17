"""Shared data and helpers for the port scanner."""

import ipaddress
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

def parse_ports(port_string):
    """Parse comma-separated ports and port ranges."""
    ports = set()

    for part in port_string.split(","):
        part = part.strip()

        if "-" in part:
            start, stop = map(int, part.split("-", 1))

            if not (1 <= start <= 65535 and 1 <= stop <= 65535):
                raise ValueError("ports must be between 1 and 65535")

            if start > stop:
                raise ValueError("range start must not exceed range end")

            ports.update(range(start, stop + 1))

        else:
            port = int(part)

            if not 1 <= port <= 65535:
                raise ValueError("ports must be between 1 and 65535")

            ports.add(port)

    return sorted(ports)

def expand_targets(text):
    """Expand a comma list of IPs, CIDR nets, dash ranges and hostnames."""
    targets = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if chunk:
            targets.extend(_expand_one(chunk))
    if not targets:
        raise ValueError("no targets given")
    return targets

def _expand_one(chunk):
    """Expand one token into a list of target addresses."""
    try:
        net = ipaddress.ip_network(chunk, strict=False)
    except ValueError:
        net = None
    if net is not None:
        if net.num_addresses == 1:
            return [str(net.network_address)]
        return [str(host) for host in net.hosts()]
    
    if "-" in chunk:
        start_text, end_text = chunk.split("-", 1)
        start = ipaddress.ip_address(start_text.strip())
        end = ipaddress.ip_address(end_text.strip())
        if int(start) > int(end):
            raise ValueError(f"range {chunk} goes backwards")
        return [str(ipaddress.ip_address(ip)) for ip in range(int(start), int(end) + 1)]

    return [chunk]   # not an IP form - pass through as a hostname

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
   