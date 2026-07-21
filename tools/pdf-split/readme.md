以下是适合您项目的 `README.md` 文件内容，您可以直接将其保存到 GitHub 仓库根目录下。这份文档包含了项目简介、功能、使用方式、开发打包说明、依赖和许可证等信息，格式清晰，便于他人快速上手。

```markdown
# PDF Split Tool · A3 → A4 试卷分割工具

一个轻量级的本地网页工具，一键将 A3 版面的 PDF 页面（如试卷）分割为两张 A4 页面，方便家用打印机打印。全程无需联网，数据本地处理，保护隐私。

<img width="2544" height="1284" alt="image" src="https://github.com/user-attachments/assets/4b309d4e-9444-4e20-ba00-911d13559185" />


---

## ✨ 功能特点

- 📄 上传 A3 版面的 PDF，自动分割为左右两半，生成新的 A4 尺寸 PDF。
- 👁️ 分割前预览效果，并显示红色虚线分割线，一目了然。
- 🚀 本地运行，无需网络，文件不上传任何服务器，安全可靠。
- 📦 提供打包好的 Windows 可执行文件（exe），双击即用，无需安装 Python。
- 🛠 源码开放，支持二次开发与自定义。

---

## 🚀 快速开始

### 方式一：直接使用 EXE（推荐非开发者）

1. 下载百度网盘中的 `main.exe`（或从 Release 页面获取）：
   ```
   链接：https://pan.baidu.com/s/1ht9g3IrYzXhE7vjnOSnMgA?pwd=g246
   提取码：g246
   ```
2. 双击 `main.exe`，系统会自动打开浏览器（如 Chrome）并访问 `http://127.0.0.1:5000`。
3. 上传您的 PDF 文件，点击“预览”查看分割效果，确认后点击“分割下载”即可获得新 PDF。

> 注：如果浏览器未自动打开，请手动在地址栏输入 `http://127.0.0.1:5000`。

### 方式二：源码运行（适合开发者）

1. **克隆仓库**
   ```bash
   git clone https://github.com/luke0805/python-toolbox.git
   cd python-toolbox/tools/pdf-split
   ```

2. **安装依赖**
   推荐使用虚拟环境（如 conda 或 venv）：
   ```bash
   pip install flask PyMuPDF Pillow
   ```

3. **运行服务**
   ```bash
   python main.py
   ```
   终端会显示 `Running on http://0.0.0.0:5000`，在浏览器中打开该地址即可使用。

---

## 🛠 开发与打包

如果您想修改代码或自行打包为 EXE，可以参考以下步骤：

### 环境准备
- Python 3.8+
- 安装依赖：`flask`, `PyMuPDF`, `Pillow`, `pyinstaller`

### 打包命令
```bash
pyinstaller --onefile --add-data "templates;templates" main.py
```
打包完成后，可执行文件位于 `dist/main.exe`。

---

## 📂 项目结构

```
pdf-split/
├── main.py              # Flask 后端主程序
├── templates/
│   └── index.html       # 前端页面（上传、预览、下载）
├── requirements.txt     # 依赖列表（建议生成）
└── README.md            # 本文件
```

---

## 📦 依赖库

| 库名          | 用途                     |
|---------------|--------------------------|
| Flask         | 提供 Web 服务与路由      |
| PyMuPDF (fitz)| PDF 解析、裁剪、生成     |
| Pillow        | 图像处理（绘制预览分割线）|
| PyInstaller   | 打包为独立可执行文件     |

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request。如果您有改进建议或发现 Bug，请随时联系。

---

## 📄 许可证

本项目采用 MIT 许可证，您可自由使用、修改、分发。

---

## 🙏 致谢

- 感谢 [DeepSeek](https://deepseek.com) 提供强大的 AI 编程辅助，全程无需手写核心代码。
- 感谢所有开源库的开发者们。

---

**祝您使用愉快！如果觉得有用，别忘了给个 ⭐ Star 支持一下～**
```

---

