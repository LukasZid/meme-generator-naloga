from io import BytesIO

from flask import Flask, render_template, request, send_file
from PIL import Image

app = Flask(__name__)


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

    # 3. Vrnitev
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
