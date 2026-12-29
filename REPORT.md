### Итоговый проект: Обработчик логов

> Разработка профессиональной консольной утилиты
> Курс «Программирование на Python»

---

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название проекта | "log-cli" — Система обработки логов |
| Предметная область| Анализ и обработка логов |
| Автор | Русинов Илья |
| Группа | ИТ-1 |
| Репозиторий | https://github.com/sos1sskA/log-cli.git |
| Дата сдачи | 30.12.2026 |
| Версия | 1.0.0 |

---

## 2. Описание предметной области

### 2.1. Что делает проект

Приложение для обработки входящих логов и их фильтрация по заданным критериям. 
Есть два режима работы: «process» и «analyze» для регулировки вывода.

### 2.2. Какие данные обрабатываются

| Поле | Тип | Описание |
|---|---|---|
| level | str | Уровень записи: INFO, ERROR, WARNING, DEBUG |
| status | int | HTTP-код ответа: 200, 404, 500 |
| path | str | Путь запроса, например /api/orders |

Формат входного файла: .txt

Обоснование выбора формата: Данные представляют собой обычный текст
разбитый на строки, каждая строка - лог

### 2.3. Пример входных данных

```
[2026-12-07 14:32:01] [INFO] /api/users 200 120ms
[2026-12-07 14:32:05] [INFO] /api/products 200 95ms
[2026-12-07 14:32:10] [ERROR] /api/users 500 234ms
[2026-12-07 14:32:15] [WARNING] /api/orders 404 45ms
[2026-12-07 14:32:20] [INFO] /api/products 200 88ms
[2026-12-07 14:32:25] [ERROR] /api/orders 500 312ms
```

---

## 3. Архитектура проекта

### 3.1. Структура каталогов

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

### 3.2. Описание модулей

| Модуль | Назначение | Связь с ЛР |
|---|---|:---:|
| `factories/` | Фабрики-замыкания для фильтрации данных | ЛР 8 |
| `decorators/` | Декораторы логирования и подсчёта вызовов | ЛР 8 |
| `analyzers/` | Класс-анализатор с магическими методами | ЛР 7, 9 |
| `pipeline/` | Класс-конвейер последовательной обработки | ЛР 8 |
| `logger.py` | Настройка логирования | ЛР 11 |
| `main.py` | CLI-интерфейс | ЛР 10 |
| `tests/` | Юнит-тесты | ЛР 12 |

### 3.3. Реализованные компоненты

Фабрики-замыкания:
- `create_level_filter(level)` — фильтр по уровню логов
- `create_status_filter(status_code)` — фильтр по статусу логов
- `create_path_filter(path_pattern)` — фильтр по пути логов
- `create_pipeline(filters)` — конвейерная фабрика

Декораторы:
- `@log_calls` — логирование вызовов
- `@count_calls` — подсчёт вызовов
- `@cache_result` — сохранение результатов в кэш

**Класс-методы:**
- `LogAnalyzer.from_file(cls, file_path, encoding)` — чтение данных из файла
- `LogAnalyzer.from_string(...)` — чтение данных из строки

Магические методы:
- `__len__`, `__str__`, `__call__`, `__iter__`

### 3.4. Аргументы CLI

| Аргумент | Короткий | Тип | Назначение |
|---|:---:|---|---|
| `--input` | `-i` | `str` | путь к входному файлу |
| `--output` | `-o` | `str` | путь к выходному файлу |
| `--mode` | `-m` | `str` | режим работы (`process`/`analyze`) |
| `--verbose` | `-v` | флаг | подробный вывод |
| `level_filter` | -l | str | фильтр по уровню |
| `status_filter` | -s | int | фильтр по статусу |
| `path_filter` | -p | str | фильтр по пути |

---

## 4. Результаты тестирования

### 4.1. Сводка тестов

| Показатель | Значение |
|---|:---:|
| Всего тестов | 14 |
| Пройдено | 14 |
| Провалено | 0 |
| Покрытие кода | 95% |

### 4.2. Вывод запуска тестов

```
platform linux -- Python 3.14.4, pytest-9.0.2, pluggy-1.6.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/ilya/log-cli
plugins: cov-5.0.0, typeguard-4.4.4
collected 14 items

tests/test_analyzers.py::test_analyzer_works PASSED                                           [  7%]
tests/test_analyzers.py::test_from_file PASSED                                                [ 14%]
tests/test_analyzers.py::test_from_file_not_found PASSED                                      [ 21%]
tests/test_analyzers.py::test_from_string PASSED                                              [ 28%]
tests/test_decorators.py::test_log_calls PASSED                                               [ 35%]
tests/test_decorators.py::test_count_calls PASSED                                             [ 42%]
tests/test_decorators.py::test_cache_result PASSED                                            [ 50%]
tests/test_factories.py::test_level_filter PASSED                                             [ 57%]
tests/test_factories.py::test_status_filter PASSED                                            [ 64%]
tests/test_factories.py::test_path_filter PASSED                                              [ 71%]
tests/test_factories.py::test_level_filter_nothing_found PASSED                               [ 78%]
tests/test_factories.py::test_status_filter_nothing_found PASSED                              [ 85%]
tests/test_factories.py::test_level_path_nothing_found PASSED                                 [ 92%]
tests/test_pipeline.py::test_pipeline PASSED                                                  [100%]

======================================== 14 passed in 0.02s =========================================
```

### 4.3. Отчёт о покрытии кода

```
platform linux -- Python 3.14.4, pytest-9.0.2, pluggy-1.6.0
rootdir: /home/ilya/log-cli
plugins: cov-5.0.0, typeguard-4.4.4
collected 14 items

tests/test_analyzers.py ....                                                                                     [ 28%]
tests/test_decorators.py ...                                                                                     [ 50%]
tests/test_factories.py ......                                                                                   [ 92%]
tests/test_pipeline.py .                                                                                         [100%]

---------- coverage: platform linux, python 3.14.4-final-0 -----------
Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
src/logcli/__init__.py                     6      0   100%
src/logcli/analyzers/__init__.py           2      0   100%
src/logcli/analyzers/analyzer.py          28      1    96%   24
src/logcli/decorators/__init__.py          2      0   100%
src/logcli/decorators/tools.py            26      0   100%
src/logcli/factories/__init__.py           2      0   100%
src/logcli/factories/transformers.py      19      6    68%   30-35
src/logcli/logger.py                      17     17     0%   1-28
src/logcli/pipeline/__init__.py            2      0   100%
src/logcli/pipeline/processor.py        Name                                   Stmts   Miss  Cover
----------------------------------------------------------
src/logcli/__init__.py                     6      0   100%
src/logcli/analyzers/__init__.py           2      0   100%
src/logcli/analyzers/analyzer.py          28      1    96%
src/logcli/decorators/__init__.py          2      0   100%
src/logcli/decorators/tools.py            26      0   100%
src/logcli/factories/__init__.py           2      0   100%
src/logcli/factories/transformers.py      19      6    68%
src/logcli/pipeline/__init__.py            2      0   100%
src/logcli/pipeline/processor.py          17      2    88%
tests/__init__.py                          0      0   100%
tests/test_analyzers.py                   27      0   100%
tests/test_decorators.py                  27      0   100%
tests/test_factories.py                   17      0   100%
tests/test_pipeline.py                    10      0   100%
----------------------------------------------------------
TOTAL                                    185      9    95%
```

### 4.4. Что покрывают тесты

| Модуль | Количество тестов | Что проверяется |
|---|:---:|---|
| Фабрики | 6 | фильтрация, пустой ввод, граничные значения |
| Декораторы | 3 | подсчёт вызовов, повторные попытки, метаданные |
| Класс-анализатор | 4 | магические методы, история операций |
| Конвейер | 1 | последовательное применение, итерация |
| Граничные случаи | 4 | пустой файл, несуществующий файл, исключения |

---

## 5. Результаты профилирования

### 5.1. Профилирование через `cProfile`

Команда запуска:
```
python -m cProfile -s cumulative main.py -i data/[input] --mode process
```

Топ-5 функций по времени выполнения:

| Функция | Вызовов | Общее время (сек) |
|---|:---:|:---:|
| main | 1 | 0.008 |
| parse_args | 1 | 0.005 |
| save_data | 1 | 0.001 |
| load_data | 1 | 0.001 |
| from_file | 1 | 0.001 |

### 5.2. Профилирование через `timeit`

| Функция | 1000 вызовов (сек) | Один вызов (мс) |
|---|:---:|:---:|
| `create_level_filter` | 0.003 | 0.003 |
| `create_status_filter` | 0.003 | 0.003 |

### 5.3. Сравнение режимов работы

| Режим | Время выполнения (сек) |
|---|:---:|
| `process` | 0.0011 |
| `analyze` | 0.0011 |

### 5.4. Узкое место и рекомендация по оптимизации

Найденное узкое место: на тестовом файле больше всего места в main.py занимает 
выполнение parse_args. Также LogPipeline.process записывает в лог каждую оставшуюся 
строку после каждого фильтра

Рекомендация: Оставить в process только количество записей после фильтра, а не все строки. 
Не кэшировать функции, которые принимают большой словарь.

---

## 6. Выводы

### 6.1. Что удалось

- Реализованы все 4 фабрики-замыкания,
  2 класс-метода, полноценный CLI с 2 режимами, логирование с уровнями,
  14 py-тестов с покрытием 95%.»]

### 6.2. Что не удалось / возникшие трудности

- Не удалось реализовать 3-ий режим mode: stats по причине нехватки времени,
а также py-тесты не покрывают 100% кода

### 6.3. Что можно улучшить в будущем

- Добавить 3-ий режим mods, а также реализовать 100% покрытие

---

## Приложение А. Примеры запуска

```
python3 main.py -i data/input.txt -m process -l "INFO"
python3 main.py -i data/input.txt -m analyze -s 200
python3 main.py -i data/input.txt -m process -p "/data/log"
python3 main.py -i data/input.txt --m analyze -l "ERROR" -s 500
```

## Приложение Б. Пример содержимого `data/app.log`

```
[2026-12-29 12:16:56] [INFO] Программа запущена в версии 1.0.0
[2026-12-29 12:16:56] [ERROR] Путь data ведёт к папке, а не к файлу
[2026-12-29 12:22:18] [INFO] Программа запущена в версии 1.0.0
[2026-12-29 12:22:18] [INFO] Файл data/input.txt успешно открыт
[2026-12-29 12:22:18] [DEBUG] Прочитано записей: 6
[2026-12-29 12:22:18] [WARNING] В конвейер 'filters' не добавлен ни один фильтр
[2026-12-29 12:22:18] [WARNING] В конвейер не добавлен ни один фильтр
[2026-12-29 12:22:18] [DEBUG] Режим: process
```

## Приложение В. История коммитов

```
* 63fd9f7 (HEAD -> report-and-readme, feature/tests) Добавил pytest в файл requirements.txt
* 68bff6c Исправил вывод в логи, добавил в __init__ фабрики и декораторы
* ab79da8 Добавил папку с тестами tests/
* ebb1828 (feature/cli) Создал логгер - logger.py
* 81131e8 Исправил ошибку в декораторах
* b87a38b Создал cli-интерфейс в main.py
* aa7ec81 (origin/features, features) Заполнил все __init__.py
* 91940dc Обновил processor.py (добавил класс-конвейер)
* 38235fa Обновил transformers.py (убрал строку с импортом)
* 7d13dc4 Обновил analyzer.py (создал класс-анализатор)
* 54fdfed Обновил main.py (перенёс чтение логов в analyzer)
* 24e567a Обновил decorators/ (создал декораторы)
* 00a2757 Обновил factories/ (фабрики-замыкания)
* 7d73524 Обновил main.py (обработка логов)
* 2eda44a Заполнил input.txt
* 44a6577 Обновил transformers.py (фабрика create_level_filter)
* 88b58d0 Добавил requirements.txt
* 50daac5 Добавил main.py
* d4f4af9 Добавил папку examples/
* 1a39e9c Добавил папку tests/
* a35272a Добавил папку src/
* 713399e Добавил папку data/
* ea8954c Добавил REPORT.md
* 2010bd7 Добавил README.md
* c44e9e7 Добавил LICENSE.md
* bff8309 Добавил .gitignore
```

---

*Отчёт подготовлен в рамках итогового проекта курса «Программирование на Python».*
