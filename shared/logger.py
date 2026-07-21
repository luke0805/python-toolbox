"""
统一的日志配置模块

提供一致的日志输出格式，支持控制台与文件双重输出。

用法:
    from shared.logger import get_logger

    logger = get_logger("my-tool")
    logger.info("处理中...")
    logger.error("出错了")
"""

import logging
import sys
from pathlib import Path
from typing import Optional


_DEFAULT_FORMAT = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
_DEFAULT_DATEFMT = "%Y-%m-%d %H:%M:%S"


def get_logger(
    name: str = "python-toolbox",
    level: int = logging.INFO,
    log_file: Optional[str] = None,
    fmt: str = _DEFAULT_FORMAT,
    datefmt: str = _DEFAULT_DATEFMT,
) -> logging.Logger:
    """
    获取配置好的 logger 实例。

    Args:
        name: logger 名称（通常为工具名）
        level: 日志级别（默认 INFO）
        log_file: 可选，日志文件路径；设置后同时输出到文件
        fmt: 日志格式字符串
        datefmt: 时间格式字符串

    Returns:
        配置完成的 logging.Logger 实例
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # 避免重复添加 handler
    if logger.handlers:
        return logger

    formatter = logging.Formatter(fmt, datefmt=datefmt)

    # 控制台 handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件 handler（可选）
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    # 不向上传播，避免重复打印
    logger.propagate = False

    return logger
