"""Logging setup: one shared logger with a quiet screen and a chatty file."""
import logging


def setup_logging(verbose=False, log_file="scan.log"):
    """Prepare console + file logging. Returns the shared logger."""
    logger = logging.getLogger("portscanner")
    logger.setLevel(logging.DEBUG)

    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.WARNING)
    console.setFormatter(logging.Formatter("%(levelname)s %(message)s"))

    logfile = logging.FileHandler(log_file, encoding="utf-8")
    logfile.setLevel(logging.DEBUG)
    logfile.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    )

    logger.addHandler(console)
    logger.addHandler(logfile)
    return logger
