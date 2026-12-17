# Python TCP Port Scanner

A multi-threaded TCP port scanner and banner grabber built using Python while learning networking and cybersecurity concepts.

## Features

- Scan multiple TCP ports concurrently.
- Scan multiple hosts using comma-separated IP addresses.
- Support CIDR subnet scanning and dash-separated IP ranges.
- Configurable maximum number of worker threads.
- Configurable connection timeout.
- Command-line interface using argparse.
- Port and target parsing.
- Identify common services (HTTP, HTTPS, SSH, FTP, etc.).
- Retrieve service banners from open ports.
- Identify service products and software versions using regular expressions.
- Generate JSON and CSV scan reports.
- Create timestamped report filenames for individual hosts.
- Display scan results and execution time.
- Handle connection timeouts and network errors.
- Thread-safe result handling using locks and queues.
- Graceful handling of user interruption (Ctrl+C).

## Technologies

- Python
- Socket Programming
- ThreadPoolExecutor
- Argparse
- TCP/IP
- Multithreading
- Thread Synchronization (Locks and Queues)
- Regular Expressions (Regex)
- JSON and CSV
- IP Address Manipulation (`ipaddress`)

## Project Structure

```text
port-scanner/
├── main.py
├── scanner.py
├── utils.py
├── banner.py
├── report.py
├── logger.py
├── race_demo.py
├── .gitignore
└── README.md
```

## Usage

### Scan a host using default settings

```bash
python main.py --host 127.0.0.1
```

### Scan specific ports

```bash
python main.py --host 127.0.0.1 --ports 22,80,443,8000
```

### Set connection timeout

```bash
python main.py --host 127.0.0.1 --ports 22,80,443 --timeout 2
```

### Configure maximum concurrent workers

```bash
python main.py --host 127.0.0.1 --max-workers 20
```

Use a smaller worker pool:

```bash
python main.py --host 127.0.0.1 --max-workers 5
```

### View help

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

## Banner Grabbing and Service Fingerprinting

- Retrieves service banners from open TCP ports.
- Identifies service information and software versions.
- Uses regular expressions to extract product names and version numbers.
- Handles connection timeouts and network errors.
- Supports SSH, FTP, HTTP and other services that send greetings or respond to requests.
- Provides an unknown-product result when a specific product or version cannot be identified.

### Banner Grabbing

Retrieve a service banner using `banner.py`:

```bash
python banner.py --host scanme.nmap.org --port 22
```

Example output:

```text
Banner from scanme.nmap.org:22:
  SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.4
```

### Service Fingerprinting

Use the `--banners` option to retrieve and identify service information from open ports:

```bash
python main.py --host scanme.nmap.org --ports 22,80,443 --banners --max-workers 20
```

Example output:

```text
Fingerprints:
  SSH: OpenSSH 9.6
  HTTP: unknown product
```

The fingerprinting feature helps identify potentially outdated software versions for defensive security assessment.

## JSON and CSV Reports

The scanner supports exporting scan results into JSON and CSV formats.

- JSON reports store structured scan information, including the host, timestamp, port status and service name.
- CSV reports store scan results in a tabular format that can be opened in spreadsheet applications.
- Timestamped filenames help maintain separate scan records.
- Reports are generated separately for each target.

### Generate a JSON report

```bash
python main.py --host 127.0.0.1 --json
```

### Generate a CSV report

```bash
python main.py --host 127.0.0.1 --csv
```

### Generate both reports

```bash
python main.py --host 127.0.0.1 --json --csv
```

Reports are saved inside the `reports/` directory.

Example:

```text
reports/
├── scan_127_0_0_1_2026-12-15_10-30-45.json
└── scan_127_0_0_1_2026-12-15_10-30-45.csv
```

## Multiple Hosts and Subnet Scanning

The scanner supports multiple targets using the `--targets` argument.

Supported target formats:

- Individual IP addresses.
- CIDR network notation.
- Dash-separated IP ranges.
- Hostnames.

### Scan multiple IP addresses

```bash
python main.py --targets "127.0.0.1,192.168.1.10" --ports 22,80
```

### Scan a CIDR subnet

```bash
python main.py --targets "192.168.1.0/30" --ports 22,80
```

### Scan an IP range

```bash
python main.py --targets "10.0.0.5-10.0.0.7" --ports 22,80
```

### Scan multiple target types together

```bash
python main.py --targets "127.0.0.1,192.168.1.0/30,scanme.nmap.org" --ports 22,80 --max-workers 20
```

The `ipaddress` module is used to process IP addresses and CIDR networks. Network and broadcast addresses are excluded when expanding normal IPv4 subnets.

The scanner calculates the total number of connection attempts before starting and displays a warning for larger scans.

## Thread Safety

- Demonstrates race conditions when multiple threads modify shared data.
- Uses `threading.Lock()` to protect shared results.
- Demonstrates `queue.Queue()` for thread-safe communication between threads.
- Uses `ThreadPoolExecutor` to manage concurrent scanning tasks without requiring manual locks for result collection.
- Uses `as_completed()` to process completed scanning tasks.
- Includes progress reporting during concurrent scans.

The `race_demo.py` file demonstrates the difference between unsafe and lock-protected counter operations.

Run the demonstration:

```bash
python race_demo.py
```

## Error Handling and Robustness

- Uses the `with` statement for automatic socket and file cleanup.
- Improved port status classification:
  - `open` – Connection successful.
  - `closed` – Connection refused.
  - `no-response` – Connection timed out.
  - `blocked` – Permission denied.
  - `error` – Other network-related errors.
- Includes specific exception handling in `scanner.py` and `banner.py`.
- Handles invalid port and target input.
- Supports graceful interruption using Ctrl+C.
- Displays partial scan results when interrupted.

## Scanning Policy and Ethics

This tool performs active network scanning. It is built for learning and may ONLY be pointed at:

- Your own machine (127.0.0.1).
- Systems in your own lab that you own.
- `scanme.nmap.org` (Nmap public practice host).

Do not scan systems you do not own or lack written permission to test.

Keep worker counts low against shared targets. An open port is not an invitation – authorization is.

Full authorization means getting it in writing BEFORE the first packet leaves your machine.

## Exit Codes

The scanner uses the following exit codes:

| Exit Code | Description |
|---|---|
| `0` | Scan completed and at least one open port was found. |
| `1` | Scan completed but no open ports were found. |
| `2` | Invalid command-line arguments or bad input. |
| `130` | Scan interrupted by the user using Ctrl+C. Partial results are displayed before exiting. |