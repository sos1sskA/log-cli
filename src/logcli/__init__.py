"""Log-cli — пакет для обработки логов."""

__version__ = "1.0.0"

from .analyzers import LogAnalyzer
from .pipeline import LogPipeline

__all__ = ["LogAnalyzer", "LogPipeline", "__version__"]
