from flask import Flask, url_for, request
from module1 import transform_string

app = Flask(__name__)


@app.route("/")
def hello():
    return f"""<h4 style='color:black'>Bitte deinen Namen eingeben:</h4>
    <form method="POST">
    <input name="text">
    <input type="submit">
    </form>
    <a href="{url_for("about")}">about</a>
    """


@app.route("/", methods=["POST"])
def my_form_post():
    text = request.form["text"]
    processed_text = "".join(e for e in text if e.isalnum())
    return transform_string(processed_text)


@app.route("/hello/<name>")
def hello_name(name):
    return f"Hallo {name}"


@app.route("/about")
def about():
    return "<h1 style='color:blue'>About!</h1>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=2000)
