# Python Toolbox

> 日常办公 / 数据处理小工具集合 —— 按功能模块化，共享公共组件，开箱即用。

## 项目特点

- **共享模块**：`shared/` 提供统一的日志、文件操作工具，避免重复造轮子
- **工具隔离**：每个工具独立成文件夹，互不干扰，可单独运行
- **零配置启动**：`scripts/` 提供一键启动脚本
- **轻量依赖**：仅依赖 `openpyxl` 与 `Pillow`，无需复杂环境

## 目录结构

```
python-toolbox/
├── shared/             # 公共复用模块
│   ├── logger.py           # 统一日志配置
│   └── file_utils.py       # 文件读写、路径处理
├── tools/              # 所有小工具
│   ├── excel-merger/       # 合并多个 Excel 文件
│   ├── image-compressor/   # 批量压缩图片
│   └── log-analyzer/       # 分析日志文件（统计级别、关键词）
├── scripts/            # 一键启动脚本
├── requirements.txt    # 公共依赖
└── .gitignore
```

## 工具一览

| 工具 | 功能 | 用法 |
|------|------|------|
| `excel-merger` | 合并多个 Excel 工作簿（按行纵向拼接） | `python tools/excel-merger/main.py --input dir --output merged.xlsx` |
| `image-compressor` | 批量压缩图片并保留长宽比 | `python tools/image-compressor/main.py --input dir --quality 70` |
| `log-analyzer` | 统计日志级别分布、提取错误关键词 | `python tools/log-analyzer/main.py --file app.log` |

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 直接运行某个工具
python tools/excel-merger/main.py --input ./excels --output merged.xlsx

# 3. 或使用一键启动脚本
bash scripts/run-excel.sh
bash scripts/run-image.sh
```

## License

MIT
