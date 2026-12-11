"""Command line interface for the port scanner tool."""

import argparse
import logging
import sys

import logger as logger_setup
import scanner
import utils


def main():
    parser = argparse.ArgumentParser(description="Scan TCP ports on a host.")
    parser.add_argument("--host", required=True, help="host to scan, for example 127.0.0.1")
    parser.add_argument("--ports", default="21,22,23,25,53,80,110,143,443,445,3306,3389", help="comma separated port list")
    parser.add_argument("--timeout", type=float, default=1.0, help="seconds to wait per port")
    parser.add_argument("--verbose", action="store_true", help="show every check on the console")
    parser.add_argument("--max-workers", type=int, default=50, help="parallel connections (1-200)")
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
        print(f"WARNING: this scan will attempt {total_checks} connections. "
            "Large scane need authorization AND patience")


    print(f"Scanning {args.host} on {len(ports)} ports...")
    watch = utils.Stopwatch()
    watch.begin()

    results = scanner.scan_ports(args.host, ports, args.timeout, max_workers=args.max_workers, progress=show_progress)
    watch.stop()

    open_count = sum(1 for _, status in results if status == utils.OPEN)
    print("  Port  Status        Service")
    for port, status in results:
       print(f"{port:>6}  {status:<12}  {utils.service_name(port)}")
    print(f"{open_count} of {len(results)} ports are open "
        f"(scan took {watch.elapsed:.1f} seconds)")
    

if __name__ == "__main__":
    main()
