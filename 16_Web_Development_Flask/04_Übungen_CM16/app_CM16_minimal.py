from flask import Flask

app = Flask(__name__)


@app.route("/")
def route():
    return "Hallo Welt!"


if __name__ == "__main__":
    # Das Keyword debug = True bewirkt u.a., dass durch das Speichern diese Files
    # der Server neu gestartet wird und damit die Änderung im Quellecode direkt umgesetzt werden.
    ## Code der View-Funktion
    print("Anfrage erhalten!")
    ##
    app.run(host="127.0.0.1", port="5000", debug=True)
