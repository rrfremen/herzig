"""logger module"""

# built-in
import logging

# external

# internal


def initiate_logger():
    # silence logs from external libraries
    logging.getLogger().setLevel(logging.CRITICAL + 1)

    # app logger
    logger = logging.getLogger('herzig')
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    # avoid duplicate handlers on re-init
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # overwrite old log files
    file_handler = logging.FileHandler('herzig.log', mode='w')
    console_handler = logging.StreamHandler()
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger