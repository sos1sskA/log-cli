import logging
from src.logcli import LogPipeline, create_level_filter, create_status_filter

LOGS = {
    "строка 1": {"level": "INFO", "path": "/a", "status": 200},
    "строка 2": {"level": "ERROR", "path": "/b", "status": 500},
}


def test_pipeline(caplog):
    caplog.set_level(logging.DEBUG, logger="logcli")
    pipeline = LogPipeline([
        create_level_filter("ERROR"),
        create_status_filter(200),
    ])

    result = pipeline.process(LOGS)

    assert result == {}
    assert "[level_filter] -> осталось 1" in caplog.messages
    assert "[status_filter] -> осталось 0" in caplog.messages
