import pytest
from src.logcli import LogAnalyzer, create_level_filter

LOGS = {
    "строка 1": {"level": "INFO", "path": "/a", "status": 200},
    "строка 2": {"level": "ERROR", "path": "/b", "status": 500},
}


def test_analyzer_works():
    analyzer = LogAnalyzer(LOGS)
    assert len(analyzer) == 2
    assert str(analyzer) == "строка 1\nстрока 2"

    result = analyzer(create_level_filter("INFO"))

    assert result is analyzer
    assert list(analyzer.logs) == ["строка 1"]
    assert analyzer.history() == ["level_filter"]
    assert len(analyzer) == 1
    assert str(analyzer) == "строка 1"


LINE = "[2026-12-07 14:32:09] [ERROR] /api/orders 500 1203ms"

def test_from_file(tmp_path):
    file = tmp_path / "input.txt"
    file.write_text(LINE + "\n", encoding="utf-8")

    analyzer = LogAnalyzer.from_file(file)

    assert analyzer.logs == {
        LINE: {"level": "ERROR", "path": "/api/orders", "status": 500}
    }


def test_from_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        LogAnalyzer.from_file(tmp_path / "not_found.txt")

def test_from_string():
    text = (
        "[2026-12-07 14:32:05] [INFO] /api/products 200 95ms\n"
        "[2026-12-07 14:32:09] [ERROR] /api/orders 500 1203ms\n"
    )

    analyzer = LogAnalyzer.from_string(text)

    assert len(analyzer) == 2
    assert analyzer.logs["[2026-12-07 14:32:09] [ERROR] /api/orders 500 1203ms"] == {
        "level": "ERROR",
        "path": "/api/orders",
        "status": 500,
    }
