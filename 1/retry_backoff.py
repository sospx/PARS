import time

def retry_backoff(retries, base_delay):
    def wrap(func):
        def try_f(*args, **kwargs):
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    if i == retries - 1:
                        raise error
                    pause = base_delay * (2 ** i)
                    time.sleep(pause)
        return try_f
    return wrap
