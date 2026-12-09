import os
from io import BytesIO

from flask import Flask, render_template, request, send_file
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

FONT_PATH = os.path.join(os.path.dirname(__file__), "fonts", "Anton-Regular.ttf")


def load_font(size):
    try:
        return ImageFont.truetype(FONT_PATH, size)
    except OSError:
        return ImageFont.load_default(size=size)


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        if draw.textlength(test, font=font) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_meme_text(img, top_text, bottom_text):
    draw = ImageDraw.Draw(img)
    width, height = img.size

    font_size = max(20, width // 10)
    font = load_font(font_size)
    stroke = max(2, font_size // 15)
    margin = height // 30
    max_text_width = width * 0.9
    line_height = int(font_size * 1.2)

    top_lines = wrap_text(draw, top_text.upper(), font, max_text_width)
    bottom_lines = wrap_text(draw, bottom_text.upper(), font, max_text_width)

    y = margin
    for line in top_lines:
        draw.text(
            (width / 2, y),
            line,
            font=font,
            fill="white",
            stroke_width=stroke,
            stroke_fill="black",
            anchor="ma",
        )
        y += line_height

    y = height - margin - line_height * len(bottom_lines)
    for line in bottom_lines:
        draw.text(
            (width / 2, y),
            line,
            font=font,
            fill="white",
            stroke_width=stroke,
            stroke_fill="black",
            anchor="ma",
        )
        y += line_height

    return img


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    # 1. Prejem
    uploaded = request.files["image"]
    top_text = request.form.get("top", "")
    bottom_text = request.form.get("bottom", "")

    # 2. Obdelava (zaenkrat samo odpremo in shranimo nazaj)
    img = Image.open(uploaded)
    img = img.convert("RGB")

    img = Image.open(uploaded)
    img = img.convert("RGB")
    img = draw_meme_text(img, top_text, bottom_text)

    # 3. Vrnitev
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
