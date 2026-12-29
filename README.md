# Log-cli - обработчик логов 

Утилита для разработчиков, позволяет фильтровать логи
по нужным критериям



### 1.Структура: 

```
├── .gitignore
├── LICENSE.md
├── README.md
├── REPORT.md
├── data
│   ├── app.log
│   ├── input.txt
│   └── output.txt
├── examples
│   └── demo_usage.sh
├── main.py
├── requirements.txt
├── src
│   └── logcli
│       ├── __init__.py
│       ├── analyzers
│       │   ├── __init__.py
│       │   └── analyzer.py
│       ├── decorators
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── factories
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── logger.py
│       └── pipeline
│           ├── __init__.py
│           └── processor.py
└── tests
    ├── __init__.py
    ├── test_analyzers.py
    ├── test_decorators.py
    ├── test_factories.py
    └── test_pipeline.py
```



### 2.Примеры запуска:

```
- python3 main.py -i data/input.txt --mode process -l "INFO"
- python3 main.py -i data/input.txt --mode analyze -s 500
- python3 main.py -i data/input.txt --mode process -l "ERROR" --verbose
```


### 3.Формат входного файла 

Формат .txt - входной файл состоит из строк с логами


### 3.1 Пример входных данных

```
[2026-12-07 14:32:01] [INFO] /api/users 200 120ms
[2026-12-07 14:32:05] [INFO] /api/products 200 95ms
[2026-12-07 14:32:10] [ERROR] /api/users 500 234ms
[2026-12-07 14:32:15] [WARNING] /api/orders 404 45ms
[2026-12-07 14:32:20] [INFO] /api/products 200 88ms
[2026-12-07 14:32:25] [ERROR] /api/orders 500 312ms
```


### 4. Таблица аргументов CLI

```
| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | `str` | путь к входному файлу |
| `--output` | `-o` | `str` | путь к выходному файлу |
| `--mode` | `-m` | `str` | режим работы (`process`/`analyze`) |
| `--verbose` | `-v` | флаг | подробный вывод |
| `level_filter` | -l | str | фильтр по уровню |
| `status_filter` | -s | int | фильтр по статусу |
| `path_filter` | -p | str | фильтр по пути |  -i, --input INPUT |
```


### 5. Тесты и профилирование 

python3 -m pip install -r requirements.txt (установка pytest) 
python3 -m pytest -v (запуск pytest)

python -m cProfile -s cumulative main.py -i data/books.json --mode process 
(запуск профилирования через cProfile)


### 6. Заключение

GitHub: https://github.com/sos1sskA/log-cli.git
Русинов Илья, ИТ-1
