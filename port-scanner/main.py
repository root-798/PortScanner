"""Command line interface for the port scanner tool."""

import argparse
import logging
import sys
import threading

import banner as banner_module
import logger as logger_setup
import report
import scanner
import utils


def main():
    parser = argparse.ArgumentParser(description="Scan TCP ports on a host.")
    parser.add_argument("--host", required=True, help="host to scan, for example 127.0.0.1")
    parser.add_argument("--ports", default="21,22,23,25,53,80,110,143,443,445,3306,3389", help="comma separated port list")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait per port")
    parser.add_argument("--verbose", action="store_true", help="show every check on the console")
    parser.add_argument("--max-workers", type=int, default=50, help="parallel connections (1-200)")
    parser.add_argument("--json", action="store_true", help="save a JSON report in reports/")
    parser.add_argument("--csv", action="store_true", help="save a CSV report in reports/")
    parser.add_argument("--banners", action="store_true", help="grab and parse banners from open ports after the scan")
    args = parser.parse_args()

    if not 1<= args.max_workers <= 200:
        print("--max-workers must be between 1 and 200")
        sys.exit(2)


    logger_setup.setup_logging(verbose=args.verbose)
    log = logging.getLogger("portscanner")

    log.debug("Starting scan of %s", args.host)

    try:
        ports = utils.parse_ports(args.ports)
    except ValueError as exc:
        print(f"Bad --ports value: {exc}")
        sys.exit(2)
    
    def show_progress(done, total):
        if done % 25 == 0 or done == total:
            print(f"  progress: {done}/{total} ports checked", flush=True) # flush=True

    total_checks = len(ports)
    if total_checks > 1000:
        print(f"\033[91mWARNING: this scan will attempt {total_checks} connections. "
            "Large scan need authorization AND patience\033[0m")


    print(f"Scanning {args.host} on {len(ports)} ports...")
    watch = utils.Stopwatch()
    watch.begin()

    # Create shared stop signal
    stop_event = threading.Event()
    
    try:
        results = scanner.scan_ports(args.host, ports, args.timeout, max_workers=args.max_workers, progress=show_progress, stop_event=stop_event)
    
    except KeyboardInterrupt:
        #pressed before the pool even started
        print("\nInterrupted before scanning started.")
        sys.exit(130)
    watch.stop()

    open_count = sum(1 for _, status in results if status == utils.OPEN)
    print("  Port  Status        Service")
    for port, status in results:
       print(f"{port:>6}  {status:<12}  {utils.service_name(port)}")
    print(f"{open_count} of {len(results)} ports are open "
        f"(scan took {watch.elapsed:.1f} seconds)")

    if args.banners:
        print("Fingerprints:")
        for port, status in results:
            if status != utils.OPEN:
                continue
            text = banner_module.polite_grab_banner(args.host, port)
            if text is None and port in(80, 8080, 8000):
                text = banner_module.http_banner(args.host, port)
            product = banner_module.parse_service(text)
            service = utils.service_name(port)
            print(f"  {service}: {product or 'unknown product'}")
            log.debug("fingerprint %s:%s -> %r", args.host, port, text)

    if args.json:
        print(f"JSON report: {report.save_json(results, args.host)}")
    if args.csv:
        print(f"CSV report:  {report.save_csv(results, args.host)}")

    if stop_event.is_set():
        print(f"\nScan interrupted - {len(results)} of {len(ports)} ports checked. "
              "Partial results above.")

        sys.exit(130)
    sys.exit(0 if open_count > 0 else 1)
    

if __name__ == "__main__":
    main()
