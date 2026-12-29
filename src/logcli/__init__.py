"""Log-cli — пакет для обработки логов."""

__version__ = "1.0.0"

from .factories import create_level_filter, create_status_filter, create_path_filter
from .decorators import log_calls, count_calls, cache_result
from .analyzers import LogAnalyzer
from .pipeline import LogPipeline

__all__ = ["create_level_filter", "create_status_filter", "create_path_filter", "log_calls", "count_calls", "cache_result", "LogAnalyzer", "LogPipeline", "__version__"]
