from functools import wraps

def memoize(size):
    def decorator(func):
        cashe, keys = {}, []
        @wraps(func)

        def wrapper(*args):
            key = args
            if key in cashe:
                return cashe[key]
            result = func(*args)
            if len(cashe) >= size:
                old_key = keys.pop(0)
                del cashe[old_key]
            cashe[key] = result
            keys.append(key)
            return result
        return wrapper

    return decorator