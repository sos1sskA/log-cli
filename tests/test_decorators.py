import logging

from src.logcli.decorators.tools import log_calls, count_calls, cache_result


def test_log_calls(caplog):
    caplog.set_level(logging.DEBUG, logger="logcli")

    @log_calls
    def double(x):
        return x * 2

    assert double(5) == 10
    assert "double(args=(5,), kwargs={}) -> 10" in caplog.text


def test_count_calls():

    @count_calls
    def double(x):
        return x * 2

    assert double.call_count == 0
    double(1)
    double(2)
    assert double.call_count == 2


def test_cache_result():
    real_calls = []

    @cache_result
    def double(x):
        real_calls.append(x)
        return x * 2

    assert double(5) == 10
    assert double(5) == 10
    assert double(7) == 14
    assert real_calls == [5, 7]
