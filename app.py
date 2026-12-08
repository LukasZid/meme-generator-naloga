from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "<h1>Pozdravljen iz Flaska!</h1>"


@app.route("/test")
def test():
    return "To je druga stran"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
