class LogPipeline:
    '''
    Класс-конвейер, который последовательно применяет фильтры
    и выводит промежуточный результат
    '''
    def __init__(self, filters):
        '''Создаёт список из фильтров'''
        self._filters = list(filters)

    def process(self, log_calls):
        '''Последовательно применяет фильтры на все логи'''
        logs = log_calls
        for f in self._filters:
            logs = f(logs)
            print(f"[{f.__name__}] -> осталось {len(logs)}")
            for line in logs:
                print("   ", line)
        return logs

    def __len__(self):
        '''Возвращает кол-во применённых фильтров'''
        return len(self._filters)

    def __iter__(self):
        '''Перебирает фильтры'''
        return iter(self._filters)
