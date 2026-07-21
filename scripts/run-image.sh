#!/usr/bin/env bash
# 一键启动：图片压缩工具
# 用法: bash scripts/run-image.sh

set -e

# 切换到仓库根目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"
cd "$ROOT_DIR"

echo "🖼  运行图片压缩工具..."

python tools/image-compressor/main.py \
  --input "${1:-./examples/photos}" \
  --output "${2:-outputs/compressed}" \
  --quality "${3:-70}"

echo "✅ 完成"
