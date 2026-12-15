from functools import wraps
import logging
import time

from app.core.exceptions import RateLimitError

logger = logging.getLogger(__name__)


def retry(times=3, delay=1):
    def decorator(func):
        wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1,times+1):
                try:
                    return func(*args, **kwargs)
                except RateLimitError:
                    if attempt==times:
                        raise
                    logger.warning("Attempt %s fail (429), %s sec baad dobara", attempt, delay)
                    time.sleep(delay)
        return wrapper
    return decorator
            