class LogAnalyzer:
    '''
    Класс, который хранит логи и применяет
    к ним фильтры
    '''

    def __init__(self, logs):
        self.logs = dict(logs)
        self._history = []

    def __call__(self, filter_func):
        self.logs = filter_func(self.logs)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self):
        return len(self.logs)

    def __str__(self):
        text = "\n".join(self.logs)
        return text

    def __getitem__(self, index):
        return list(self.logs)[index]

    @classmethod
    def from_file(cls, file_path: str, encoding: str = "utf-8"):
        with open(file_path, "r", encoding=encoding) as f:
            return cls.from_string(f.read())

    @classmethod
    def from_string(cls, text: str):
        log_calls = {}
        for log in text.splitlines():
            date_part, time_part, raw_level, path, raw_status, duration = log.split()
            log_calls[log] = {
                "level": raw_level.strip("[]"),
                "path": path,
                "status": int(raw_status),
            }
        return cls(log_calls)

    def history(self):
        return self._history
