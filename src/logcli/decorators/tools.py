import logging
from functools import wraps

logger = logging.getLogger("logcli.decorators")

def log_calls(func):
    '''
    Декоратор: выводит в консоль инфу о каждом вызове функции
    '''
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        logger.debug(f"[log] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result
    return wrapper

def count_calls(func):
    '''
    Декоратор: считает кол-во вызовов декорированной функции
    '''
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def cache_result(func):
    '''
    Декоратор: запоминает в кэше результаты выполнения функций
    '''
    cache = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = repr((args, kwargs))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]
    return wrapper
