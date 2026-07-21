"""
工具：Excel 合并器

将指定目录下所有 Excel 文件（.xlsx / .xls）按行纵向拼接成一个工作簿。

用法:
    python main.py --input ./excels --output merged.xlsx
    python main.py --input ./excels --output merged.xlsx --sheet "Sheet1"
"""

import sys
import argparse
from pathlib import Path

# 将项目根目录加入 Python 路径，使 shared 模块可被导入
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from shared.logger import get_logger
from shared.file_utils import list_files, ensure_dir

logger = get_logger("excel-merger")

try:
    from openpyxl import Workbook, load_workbook
except ImportError:
    logger.error("缺少依赖 openpyxl，请先执行: pip install -r requirements.txt")
    sys.exit(1)


def merge_excels(
    input_dir: str,
    output_path: str,
    sheet_name: str = None,
    skip_header: bool = True,
):
    """
    合并目录下所有 Excel 文件。

    Args:
        input_dir: 输入目录（含多个 Excel）
        output_path: 输出文件路径
        sheet_name: 指定读取的工作表名；为 None 时读取第一个工作表
        skip_header: 是否跳过每个文件的表头（仅保留第一个文件的表头）
    """
    excel_files = list_files(input_dir, ext=".xlsx") + list_files(input_dir, ext=".xls")
    excel_files = [f for f in excel_files if not f.name.startswith("~$")]  # 排除临时文件

    if not excel_files:
        logger.warning(f"在 {input_dir} 下未找到任何 Excel 文件")
        return

    logger.info(f"找到 {len(excel_files)} 个 Excel 文件")

    wb_out = Workbook()
    ws_out = wb_out.active
    ws_out.title = "Merged"

    total_rows = 0
    is_first = True

    for excel_file in excel_files:
        logger.info(f"正在处理: {excel_file.name}")
        wb = load_workbook(excel_file, read_only=True, data_only=True)
        ws = wb[sheet_name] if sheet_name else wb.active

        for row_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            # 跳过表头（非首个文件且 skip_header 开启）
            if not is_first and skip_header and row_idx == 1:
                continue
            # 跳过完全空的行
            if all(cell is None for cell in row):
                continue
            ws_out.append(row)
            total_rows += 1

        wb.close()
        is_first = False

    ensure_dir(Path(output_path).parent)
    wb_out.save(output_path)
    logger.info(f"✅ 合并完成: {output_path}（共 {total_rows} 行数据）")


def main():
    parser = argparse.ArgumentParser(description="Excel 合并工具")
    parser.add_argument("--input", "-i", type=str, required=True, help="输入目录（含多个 Excel）")
    parser.add_argument("--output", "-o", type=str, default="outputs/merged.xlsx", help="输出文件路径")
    parser.add_argument("--sheet", "-s", type=str, default=None, help="指定工作表名（默认第一个）")
    parser.add_argument("--keep-header", action="store_true", help="保留每个文件的表头（默认只保留第一个）")
    args = parser.parse_args()

    logger.info("=" * 50)
    logger.info("  📊 Excel 合并工具")
    logger.info("=" * 50)

    merge_excels(
        input_dir=args.input,
        output_path=args.output,
        sheet_name=args.sheet,
        skip_header=not args.keep_header,
    )


if __name__ == "__main__":
    main()
