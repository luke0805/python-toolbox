import os
import base64
import io
import tempfile
import traceback
from flask import Flask, render_template, request, send_file, jsonify
import fitz
from PIL import Image, ImageDraw

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

def pdf_page_to_base64(page, dpi=150, show_cut_line=True):
    try:
        mat = fitz.Matrix(dpi / 72, dpi / 72)
        pix = page.get_pixmap(matrix=mat)
        img_data = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_data))

        if show_cut_line:
            draw = ImageDraw.Draw(img)
            width, height = img.size
            mid_x = width // 2
            dash_len = 10
            gap_len = 10
            y = 0
            while y < height:
                y_end = min(y + dash_len, height)
                draw.line([(mid_x, y), (mid_x, y_end)], fill="red", width=3)
                y += dash_len + gap_len

        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        return f"data:image/png;base64,{img_base64}"
    except Exception as e:
        raise RuntimeError(f"渲染页面失败: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/preview', methods=['POST'])
def preview():
    try:
        if 'pdf_file' not in request.files:
            return jsonify({'error': '未上传文件'}), 400
        file = request.files['pdf_file']
        if file.filename == '':
            return jsonify({'error': '文件名为空'}), 400

        pdf_bytes = file.read()
        if not pdf_bytes:
            return jsonify({'error': '文件内容为空'}), 400

        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        previews = []
        for page_num in range(len(doc)):
            page = doc[page_num]
            img_b64 = pdf_page_to_base64(page, dpi=150, show_cut_line=True)
            previews.append(img_b64)
        doc.close()
        return jsonify({'previews': previews})
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'服务器错误: {str(e)}'}), 500

@app.route('/split', methods=['POST'])
def split_pdf():
    try:
        if 'pdf_file' not in request.files:
            return jsonify({'error': '未上传文件'}), 400
        file = request.files['pdf_file']
        if file.filename == '':
            return jsonify({'error': '文件名为空'}), 400

        pdf_bytes = file.read()
        if not pdf_bytes:
            return jsonify({'error': '文件内容为空'}), 400

        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        new_doc = fitz.open()

        for page_num in range(len(doc)):
            page = doc[page_num]
            rect = page.rect
            width, height = rect.width, rect.height
            mid_x = width / 2

            # 左半页
            left_rect = fitz.Rect(0, 0, mid_x, height)
            left_pix = page.get_pixmap(clip=left_rect, dpi=150)
            left_page = new_doc.new_page(width=mid_x, height=height)
            # 使用 left_page.rect 作为插入区域，图像会拉伸填满
            left_page.insert_image(left_page.rect, pixmap=left_pix)

            # 右半页
            right_rect = fitz.Rect(mid_x, 0, width, height)
            right_pix = page.get_pixmap(clip=right_rect, dpi=150)
            right_page = new_doc.new_page(width=mid_x, height=height)
            right_page.insert_image(right_page.rect, pixmap=right_pix)

        output = io.BytesIO()
        new_doc.save(output)
        new_doc.close()
        doc.close()
        output.seek(0)

        return send_file(
            output,
            as_attachment=True,
            download_name='split_output.pdf',
            mimetype='application/pdf'
        )
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'服务器错误: {str(e)}'}), 500

if __name__ == '__main__':
    import webbrowser
    import threading
    import os

    # 仅在非 reloader 进程中打开浏览器（避免 debug 模式下重复打开）
    if not os.environ.get('WERKZEUG_RUN_MAIN'):
        def open_browser():
            webbrowser.open('http://127.0.0.1:5000')
        threading.Timer(1.5, open_browser).start()

    app.run(debug=False, host='0.0.0.0', port=5000)