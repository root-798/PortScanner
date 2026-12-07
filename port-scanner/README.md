# Python TCP Port Scanner

A multi-threaded TCP port scanner and banner grabber built using Python while learning networking and cybersecurity concepts.

## Features
- Scan multiple TCP ports.
- Configurable timeout.
- Command-line interface using argparse.
- Port validation.
- Identify common services (HTTP, HTTPS, SSH, FTP, etc.).
- Display scan results and execution time.

## Technologies
- Python
- Socket Programming
- Argparse
- TCP/IP

## Project Structure

```text
port-scanner/
├── scanner.py
├── main.py
├── utils.py
├── banner.py
└── README.md
```

## Usage

Scan a host:

```bash
python main.py --host 127.0.0.1
```

Scan specific ports:

```bash
python main.py --host 127.0.0.1 --ports 22,80,443,8000
```

Set timeout:

```bash
python main.py --host 127.0.0.1 --ports 22,80,443 --timeout 2
```

View help:

```bash
python main.py --help
```

## Supported Services

| Port | Service |
|---|---|
| 21 | FTP |
| 22 | SSH |
| 23 | Telnet |
| 25 | SMTP |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |
| 445 | SMB |
| 3306 | MySQL |
| 3389 | RDP |

### Banner Grabbing
- Retrieves service banners from open TCP ports.
- Identifies service information and software versions.
- Handles connection timeouts and network errors.
- Supports SSH, FTP, and other services that send greetings automatically.

**Usage:**
```bash
python banner.py --host scanme.nmap.org --port 22
```

**Example Output:**
```text
Banner from scanme.nmap.org:22:
  SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.4
```

### Error Handling and Robustness
- Added `with` statement for automatic socket cleanup.
- Improved port status classification:
  - `open` – Connection successful.
  - `closed` – Connection refused.
  - `no-response` – Connection timed out.
  - `blocked` – Permission denied.
  - `error` – Other network-related errors.
- Added specific exception handling in `scanner.py` and `banner.py`.
- Improved banner grabbing error reporting.