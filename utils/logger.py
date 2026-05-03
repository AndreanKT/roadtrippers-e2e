import logging


def get_logger(name: str) -> logging.Logger:
    """Create and return a logger with consistent formatting.
    Format: 2026-01-01 12:00:00 | INFO | module.name | message
    Prevents duplicate handlers if logger is called multiple times.
    """
    logger = logging.getLogger(name)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)

    return logger