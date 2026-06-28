import logging
import os


def setup_logger(logger_name, log_file):

    # Create logs folder if not exists
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(logger_name)

    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if not logger.handlers:

        file_handler = logging.FileHandler(log_file)

        formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger