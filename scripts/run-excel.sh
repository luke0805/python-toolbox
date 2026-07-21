#!/usr/bin/env bash
# 一键启动：Excel 合并工具
# 用法: bash scripts/run-excel.sh

set -e

# 切换到仓库根目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"
cd "$ROOT_DIR"

echo "📊 运行 Excel 合并工具..."

python tools/excel-merger/main.py \
  --input "${1:-./examples/excels}" \
  --output "${2:-outputs/merged.xlsx}"

echo "✅ 完成"
