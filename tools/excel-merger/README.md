# Excel 合并工具

## 功能

将指定目录下的所有 Excel 文件（`.xlsx` / `.xls`）按行**纵向拼接**成一个工作簿。

- 自动跳过临时文件（以 `~$` 开头）
- 默认只保留第一个文件的表头，其余文件表头自动跳过
- 自动跳过整行空白的数据

## 用法

```bash
# 基本用法
python tools/excel-merger/main.py --input ./excels --output outputs/merged.xlsx

# 指定工作表
python tools/excel-merger/main.py --input ./excels --output merged.xlsx --sheet "Sheet1"

# 保留所有文件的表头（不跳过）
python tools/excel-merger/main.py --input ./excels --output merged.xlsx --keep-header
```

## 参数

| 参数 | 简写 | 默认值 | 说明 |
|------|------|--------|------|
| `--input` | `-i` | 必填 | 输入目录（含多个 Excel） |
| `--output` | `-o` | `outputs/merged.xlsx` | 输出文件路径 |
| `--sheet` | `-s` | 第一个工作表 | 指定读取的工作表名 |
| `--keep-header` | — | 关闭 | 保留每个文件的表头 |

## 注意事项

- 依赖 `openpyxl`，使用前请 `pip install -r requirements.txt`
- 各 Excel 文件建议列结构一致，否则合并后列会错位
- 支持大文件（使用 `read_only` 模式读取）
