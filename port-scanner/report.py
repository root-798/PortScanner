"""Save scan results as JSON and CSV reports."""

import csv
import json
from datetime import datetime
from pathlib import Path

import utils


def report_path(host, out_dir, extension):
    """Build a name like reports/scan_127_0_0_1_2026-01-19_10-42-07.json."""
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_host = str(host).replace(".", "_").replace("/", "_")
    directory = Path(out_dir)
    directory.mkdir(exist_ok=True)
    return directory / f"scan_{safe_host}_{stamp}.{extension}"

def save_json(results, host, out_dir="reports"):
    """Write results as JSON. Returns the path written."""
    path = report_path(host, out_dir, "json")
    payload = {
        "host": str(host),
        "scanned_at": datetime.now().isoformat(timespec="seconds"),
        "results": [
            {"port": port, "status": status, "service": utils.service_name(port)}
            for port, status in results
        ],
    }
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
    return path

def save_csv(results, host, out_dir="reports"):
    """Write results as CSV. Returns the path written."""
    path = report_path(host, out_dir, "csv")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["host", "port", "status", "service"])
        for port, status in results:
            writer.writerow([host, port, status, utils.service_name(port)])
    return path
