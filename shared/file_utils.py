"""
文件操作工具模块

封装常用的文件读写、路径处理、批量扫描等功能。

用法:
    from shared.file_utils import ensure_dir, list_files, read_text, write_text

    ensure_dir("./output")
    files = list_files("./data", ext=".txt")
    content = read_text("a.txt")
    write_text("b.txt", "hello")
"""

import os
from pathlib import Path
from typing import List, Optional, Union


def ensure_dir(path: Union[str, Path]) -> Path:
    """
    确保目录存在，不存在则创建。

    Args:
        path: 目录路径

    Returns:
        创建/已存在的目录 Path 对象
    """
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def list_files(
    directory: Union[str, Path],
    ext: Optional[str] = None,
    recursive: bool = True,
) -> List[Path]:
    """
    列出目录下的文件。

    Args:
        directory: 目标目录
        ext: 文件扩展名过滤（如 ".xlsx"）；为 None 时返回所有文件
        recursive: 是否递归子目录

    Returns:
        匹配的文件 Path 列表（已排序）
    """
    p = Path(directory)
    if not p.exists():
        return []

    pattern = f"**/*{ext}" if ext else "**/*"
    if recursive:
        files = [f for f in p.glob(pattern) if f.is_file()]
    else:
        files = [f for f in p.glob(f"*{ext}" if ext else "*") if f.is_file()]

    return sorted(files)


def read_text(path: Union[str, Path], encoding: str = "utf-8") -> str:
    """
    读取文本文件内容。

    Args:
        path: 文件路径
        encoding: 编码格式（默认 utf-8）

    Returns:
        文件文本内容
    """
    return Path(path).read_text(encoding=encoding)


def write_text(
    content: str,
    path: Union[str, Path],
    encoding: str = "utf-8",
) -> Path:
    """
    写入文本内容到文件（自动创建父目录）。

    Args:
        content: 要写入的文本
        path: 目标文件路径
        encoding: 编码格式（默认 utf-8）

    Returns:
        写入的文件 Path 对象
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding=encoding)
    return p


def get_file_size(path: Union[str, Path], unit: str = "MB") -> float:
    """
    获取文件大小。

    Args:
        path: 文件路径
        unit: 单位，支持 B / KB / MB / GB（默认 MB）

    Returns:
        文件大小（浮点数）
    """
    size_bytes = Path(path).stat().st_size
    units = {"B": 1, "KB": 1024, "MB": 1024 ** 2, "GB": 1024 ** 3}
    divisor = units.get(unit.upper(), 1024 ** 2)
    return round(size_bytes / divisor, 3)
