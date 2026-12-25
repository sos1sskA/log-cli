from main import log_calls

def create_level_filter(level):
    '''
    Замыкание: выбирает вызовы определённого уровня
    '''
    def level_filter(log_calls):
        return {log: t for log, t in log_calls.items() if t["level"] == level}
    return level_filter

def create_status_filter(status_code):
    '''
    Замыкание: выбирает вызовы определённого статуса
    '''
    def status_filter(log_calls):
        return {log: t for log, t in log_calls.items() if t["status"] == status_code}
    return status_filter

def create_path_filter(path_pattern):
    '''
    Замыкание: выбирает вызовы с определённым путём
    '''
    def path_filter(log_calls):
        return {log: t for log, t in log_calls.items() if t["path"] == path_pattern}
    return path_filter

def create_pipeline(filters):
    '''
    Замыкание: прогоняет логи последовательно
    через все фильтры
    '''
    def pipeline(log_calls):
        result = log_calls
        for f in filters:
            result = f(result)
        return result
    return pipeline
