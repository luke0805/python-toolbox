"""
工具：图片压缩器

批量压缩目录下所有图片，保留长宽比，支持 JPEG / PNG / WEBP。

用法:
    python main.py --input ./photos --output ./compressed --quality 70
"""

import sys
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from shared.logger import get_logger
from shared.file_utils import list_files, ensure_dir, get_file_size

logger = get_logger("image-compressor")

try:
    from PIL import Image
except ImportError:
    logger.error("缺少依赖 Pillow，请先执行: pip install -r requirements.txt")
    sys.exit(1)

SUPPORTED_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def compress_image(
    src: Path,
    dst: Path,
    quality: int = 70,
    max_size: int = None,
):
    """
    压缩单张图片。

    Args:
        src: 源图片路径
        dst: 目标图片路径
        quality: JPEG/WEBP 质量（1-100）
        max_size: 可选，最长边像素上限；超过则等比缩放
    """
    img = Image.open(src).convert("RGB")

    # 等比缩放
    if max_size and max(img.width, img.height) > max_size:
        ratio = max_size / max(img.width, img.height)
        new_size = (int(img.width * ratio), int(img.height * ratio))
        img = img.resize(new_size, Image.LANCZOS)

    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst, quality=quality, optimize=True)
    return dst


def batch_compress(
    input_dir: str,
    output_dir: str,
    quality: int = 70,
    max_size: int = None,
):
    """
    批量压缩目录下的图片。

    Args:
        input_dir: 输入目录
        output_dir: 输出目录
        quality: 压缩质量
        max_size: 最长边像素上限（可选）
    """
    images = [f for f in list_files(input_dir) if f.suffix.lower() in SUPPORTED_EXT]

    if not images:
        logger.warning(f"在 {input_dir} 下未找到支持的图片文件")
        return

    ensure_dir(output_dir)
    logger.info(f"找到 {len(images)} 张图片，开始压缩（quality={quality}）")

    total_before = 0.0
    total_after = 0.0

    for img_path in images:
        before = get_file_size(img_path, "KB")
        total_before += before

        dst = Path(output_dir) / img_path.name
        compress_image(img_path, dst, quality=quality, max_size=max_size)

        after = get_file_size(dst, "KB")
        total_after += after
        logger.info(f"  {img_path.name}: {before:.1f}KB → {after:.1f}KB "
                    f"(节省 {max(0, before - after):.1f}KB)")

    saved = total_before - total_after
    ratio = (saved / total_before * 100) if total_before else 0
    logger.info(f"✅ 压缩完成: 总计 {total_before:.1f}KB → {total_after:.1f}KB "
                f"(节省 {ratio:.1f}%)")


def main():
    parser = argparse.ArgumentParser(description="图片压缩工具")
    parser.add_argument("--input", "-i", type=str, required=True, help="输入目录")
    parser.add_argument("--output", "-o", type=str, default="outputs/compressed", help="输出目录")
    parser.add_argument("--quality", "-q", type=int, default=70, help="压缩质量 (1-100)")
    parser.add_argument("--max-size", type=int, default=None, help="最长边像素上限（可选）")
    args = parser.parse_args()

    logger.info("=" * 50)
    logger.info("  🖼  图片压缩工具")
    logger.info("=" * 50)

    batch_compress(
        input_dir=args.input,
        output_dir=args.output,
        quality=args.quality,
        max_size=args.max_size,
    )


if __name__ == "__main__":
    main()
