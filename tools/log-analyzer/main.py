"""
工具：日志分析器

读取日志文件，统计各级别（INFO/WARNING/ERROR/DEBUG）出现次数，
提取 ERROR 行中的关键词，并输出汇总报告。

用法:
    python main.py --file ./data/app.log
    python main.py --file ./data/app.log --top 10
"""

import sys
import re
import argparse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from shared.logger import get_logger
from shared.file_utils import ensure_dir

logger = get_logger("log-analyzer")

# 日志级别正则（匹配 "LEVEL" 或 "LEVEL:" 形式）
LEVEL_PATTERN = re.compile(r"\b(DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL|TRACE)\b", re.IGNORECASE)

# 错误关键词提取正则（匹配常见的错误特征）
ERROR_KEYWORDS = [
    r"timeout",
    r"connection refused",
    r"null pointer",
    r"exception",
    r"failed",
    r"denied",
    r"unauthorized",
    r"not found",
    r"overflow",
]


def analyze_log(file_path: str, top_n: int = 5):
    """
    分析单个日志文件。

    Args:
        file_path: 日志文件路径
        top_n: 显示出现最多的关键词数量

    Returns:
        分析结果字典
    """
    p = Path(file_path)
    if not p.exists():
        logger.error(f"日志文件不存在: {file_path}")
        return None

    level_counter = Counter()
    error_keyword_counter = Counter()
    total_lines = 0
    error_lines = []

    with p.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            total_lines += 1
            line_lower = line.lower()

            # 统计级别
            match = LEVEL_PATTERN.search(line)
            if match:
                level = match.group(1).upper()
                if level == "WARN":
                    level = "WARNING"
                level_counter[level] += 1

            # 提取错误关键词
            if "error" in line_lower or "exception" in line_lower or "critical" in line_lower:
                error_lines.append(line.strip())
                for kw in ERROR_KEYWORDS:
                    if re.search(kw, line_lower):
                        error_keyword_counter[kw] += 1

    result = {
        "file": str(p),
        "total_lines": total_lines,
        "levels": dict(level_counter),
        "error_count": len(error_lines),
        "top_keywords": error_keyword_counter.most_common(top_n),
        "sample_errors": error_lines[:3],
    }
    return result


def print_report(result: dict):
    """打印分析报告。"""
    if not result:
        return

    logger.info("=" * 50)
    logger.info(f"  📋 日志分析报告: {Path(result['file']).name}")
    logger.info("=" * 50)
    logger.info(f"总行数:    {result['total_lines']}")
    logger.info(f"错误行数:  {result['error_count']}")

    logger.info("\n级别分布:")
    for level, count in result["levels"].items():
        logger.info(f"  {level:<10} {count}")

    if result["top_keywords"]:
        logger.info(f"\nTop {len(result['top_keywords'])} 错误关键词:")
        for kw, count in result["top_keywords"]:
            logger.info(f"  {kw:<20} {count}")

    if result["sample_errors"]:
        logger.info("\n错误样例:")
        for err in result["sample_errors"]:
            logger.info(f"  > {err[:80]}")

    logger.info("\n" + "=" * 50)


def main():
    parser = argparse.ArgumentParser(description="日志分析工具")
    parser.add_argument("--file", "-f", type=str, default="tools/log-analyzer/data/app.log",
                        help="日志文件路径")
    parser.add_argument("--top", "-t", type=int, default=5, help="显示前 N 个错误关键词")
    args = parser.parse_args()

    result = analyze_log(args.file, top_n=args.top)
    if result:
        print_report(result)


if __name__ == "__main__":
    main()
