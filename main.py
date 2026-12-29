from pathlib import Path
from datetime import datetime
import sys
import argparse

from src.logcli.logger import setup_logging
from src.logcli.factories import create_level_filter, create_status_filter, create_path_filter
from src.logcli import LogAnalyzer, LogPipeline, __version__

def parse_args():
    parser = argparse.ArgumentParser(description="Обработка логов")
    parser.add_argument("-i", "--input", required=True, help="Путь ко входному файлу")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Путь к выходному файлу")
    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze"],
        default="process",
        help="Режим работы: process или analyze"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    parser.add_argument("-l", "--level-filter", type=str, help="Фильтр логов по уровню")
    parser.add_argument("-s", "--status-filter", type=int, help="Фильтр логов по статусу")
    parser.add_argument("-p", "--path-filter", type=str, help="Фильтр логов по пути")
    return parser.parse_args()

def main():

    args = parse_args()
    path_in = Path(args.input)
    path_out = Path(args.output)
    path_log = Path("data/app.log")
    logger = setup_logging(Path("data/app.log"), args.verbose)

    logger.info(f"Программа запущена в версии {__version__}")
    print(f"Программа запущена в версии {__version__}")

    def load_data(path):
        analyzer = LogAnalyzer.from_file(path)
        if len(analyzer) == 0:
            logger.warning(f"Файл {path} пустой")
        else:
            logger.info(f"Файл {path} успешно открыт")
        logger.debug(f"Прочитано записей: {len(analyzer)}")
        return analyzer

    try:
        analyzer = load_data(path_in)
    except FileNotFoundError:
        logger.error(f"Файл {path_in} не существует")
        sys.exit(1)
    except IsADirectoryError:
        logger.error(f"Путь {path_in} ведёт к папке, а не к файлу")
        sys.exit(1)
    except PermissionError:
        logger.error(f"Нет прав на чтение файла {path_in}")
        sys.exit(1)
    except OSError as e:
        logger.error(f"Файл {path_in}: {e}")
        sys.exit(1)
    except ValueError:
        logger.error(f"Неверный формат файла: {path_in}")
        sys.exit(3)

    def save_data(path, result):
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "a", encoding="utf-8") as f:
                f.write(result)
            logger.info(f"Файл {path} успешно обновлён")
        except PermissionError:
            logger.error(f"Нет прав на запись в файл {path}")
            sys.exit(2)
        except IsADirectoryError:
            logger.error(f"Путь {path} ведёт к папке, а не к файлу")
            sys.exit(1)
        except OSError as e:
            logger.error(f"Файл {path}: {e}")
            sys.exit(1)

    filters = []
    if args.level_filter:
        filters.append(create_level_filter(args.level_filter))
    if args.status_filter:
        filters.append(create_status_filter(args.status_filter))
    if args.path_filter:
        filters.append(create_path_filter(args.path_filter))
    if len(filters) == 0:
        logger.warning(f"В конвейер 'filters' не добавлен ни один фильтр")

    filters = []
    if args.level_filter:
        filters.append(create_level_filter(args.level_filter))
        logger.debug(f"Фильтр по уровню: {args.level_filter}")
    if args.status_filter is not None:
        filters.append(create_status_filter(args.status_filter))
        logger.debug(f"Фильтр по статусу: {args.status_filter}")
    if args.path_filter:
        filters.append(create_path_filter(args.path_filter))
        logger.debug(f"Фильтр по пути: {args.path_filter}")
    if not filters:
        logger.warning("В конвейер не добавлен ни один фильтр")

    logger.debug(f"Режим: {args.mode}")

    if args.mode == "process":
        found = LogPipeline(filters).process(analyzer.logs)
    else:
        for f in filters:
            analyzer(f)
        found = analyzer.logs

    logger.debug(f"После фильтрации осталось: {len(found)}")

    result = "\nОтфильтрованные логи:\n\n"
    for line in found:
        result += line + "\n"

    if args.mode == "analyze":
        result += "\nИстория изменений:\n\n" + "\n".join(analyzer.history()) + "\n"

    save_data(path_out, result)


if __name__ == "__main__":
    main()
