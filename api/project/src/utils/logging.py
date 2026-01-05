import logging

loglevel_map = {
    "debug": logging.DEBUG,
    "info": logging.INFO,
    "warning": logging.WARNING,
    "error": logging.ERROR,
    "critical": logging.CRITICAL,
}

# Log message format
LOG_FORMAT = "[%(asctime)s] | [%(levelname)s]: %(message)s"

# Instantiate logger instanceQ
logger = logging.getLogger(__name__)
logger.setLevel(
    logging.INFO
)  # Controls the logging level, only logs with severity >= will be shown
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(LOG_FORMAT))
logger.addHandler(handler)
logger.propagate = False
