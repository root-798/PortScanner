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
