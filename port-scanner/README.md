# Python TCP Port Scanner

A multi-threaded TCP port scanner and banner grabber built using Python while learning networking and cybersecurity concepts.

## Features
- Scan multiple TCP ports concurrently.
- Configurable maximum number of worker threads.
- Configurable connection timeout.
- Command-line interface using argparse.
- Port validation.
- Identify common services (HTTP, HTTPS, SSH, FTP, etc.).
- Display scan results and execution time.
- Retrieve service banners from open ports.
- Handle connection timeouts and network errors.
- Thread-safe result handling using locks and queues.

## Technologies
- Python
- Socket Programming
- ThreadPoolExecutor
- Argparse
- TCP/IP
- Multithreading
- Thread Synchronization (Locks and Queues)

## Project Structure

```text
port-scanner/
├── scanner.py
├── main.py
├── utils.py
├── banner.py
├── race_demo.py
└── README.md
```

## Usage

Scan a host using the default settings:

```bash
python main.py --host 127.0.0.1
```

Scan specific ports:

```bash
python main.py --host 127.0.0.1 --ports 22,80,443,8000
```

Set connection timeout:

```bash
python main.py --host 127.0.0.1 --ports 22,80,443 --timeout 2
```

Set the maximum number of concurrent workers:

```bash
python main.py --host 127.0.0.1 --max-workers 20
```

Use a smaller worker pool:

```bash
python main.py --host 127.0.0.1 --max-workers 5
```

View help:

```bash
python main.py --help
```

## Worker Configuration

| Option | Default | Allowed Values |
|---|---:|---|
| `--max-workers` | 50 | 1–200 |
| `--timeout` | 1 second | Positive values |
| `--ports` | Default port list | Comma-separated ports |

The `--max-workers` option controls how many port-scanning tasks can run concurrently. The scanner uses Python's `ThreadPoolExecutor` to manage and reuse worker threads.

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

## Banner Grabbing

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

## Thread Safety

- Demonstrates race conditions when multiple threads modify shared data.
- Uses `threading.Lock()` to protect shared results.
- Demonstrates `queue.Queue()` for thread-safe communication between threads.
- Uses `ThreadPoolExecutor` to manage concurrent scanning tasks without requiring manual locks for result collection.

The `race_demo.py` file demonstrates the difference between unsafe and lock-protected counter operations.

Run the demonstration:

```bash
python race_demo.py
```

## Error Handling and Robustness

- Uses the `with` statement for automatic socket cleanup.
- Improved port status classification:
  - `open` – Connection successful.
  - `closed` – Connection refused.
  - `no-response` – Connection timed out.
  - `blocked` – Permission denied.
  - `error` – Other network-related errors.
- Includes specific exception handling in `scanner.py` and `banner.py`.
- Improves banner-grabbing error reporting.

## Scanning policy and ethics

This tool performs active network scanning. It is built for learning and may ONLY be pointed at:
- your own machine (127.0.0.1)
- systems in your own lab that you own
- scanme.nmap.org (Nmap public practice host)

Do not scan systems you do not own or lack written permission to test.
Keep worker counts low against shared targets. An open port is not an invitation - authorization is. Full authorization means getting it in writing BEFORE the first
packet leaves your machine.

### Exit Codes

The scanner uses the following exit codes:

| Exit Code | Description |
|---|---|
| `0` | Scan completed and at least one open port was found. |
| `1` | Scan completed but no open ports were found. |
| `2` | Invalid command-line arguments or bad input. |
| `130` | Scan interrupted by the user using Ctrl+C. Partial results are displayed before exiting. |
   