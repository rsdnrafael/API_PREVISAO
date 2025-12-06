from loguru import logger

logger.add("logs.log", rotation="1 MB", retention="5 days", compression="zip")

def get_logger():
    return logger