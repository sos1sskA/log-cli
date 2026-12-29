from src.logcli.factories import create_level_filter, create_status_filter, create_path_filter

LOGS = {
    "строка 1": {"level": "INFO", "path": "/a", "status": 200},
    "строка 2": {"level": "ERROR", "path": "/b", "status": 500},
    "строка 3": {"level": "WARNING", "path": "/c", "status": 100},
}

def test_level_filter():
    result = create_level_filter("ERROR")(LOGS)
    assert list(result) == ["строка 2"]

def test_status_filter():
    result = create_status_filter(200)(LOGS)
    assert list(result) == ["строка 1"]

def test_path_filter():
    result = create_path_filter("/c")(LOGS)
    assert list(result) == ["строка 3"]

def test_level_filter_nothing_found():
    assert create_level_filter("DEBUG")(LOGS) == {}

def test_status_filter_nothing_found():
    assert create_status_filter(300)(LOGS) == {}

def test_level_path_nothing_found():
    assert create_path_filter("/d")(LOGS) == {}
