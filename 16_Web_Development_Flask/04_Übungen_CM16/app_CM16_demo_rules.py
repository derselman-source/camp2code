from flask import Flask, escape

app = Flask(__name__)


# Pathvariabelen auslesen
@app.route("/<var>")
def viewfunction_rule1(var):
    """Zeigt Varibale an."""
    print(" - rule1: ", var, type(var))
    return escape(
        f"Rule 1 mit /rule1/<var>. Die gelesene Variable vom Type {type(var)} lautet {var}."
    )


@app.route("/<int:var>")
def viewfunction_rule2(var):
    """Zeigt Varibale an."""
    print(" - rule2: ", var, type(var))
    return escape(
        f"Rule 2 mit /rule2/<int:var>. Die gelesene Variable vom Type {type(var)} lautet {var}."
    )


@app.route("/<path:var>")
def viewfunction_rule3(var):
    """Zeigt Varibale an."""
    print(" - rule3: ", var, type(var))
    return escape(
        f"Rule 3 mit /rule1/<path:var>. Die gelesene Variable vom Type {type(var)} lautet {var}."
    )


# Pathvariabelen auslesen
@app.route("/<var1>/<int:var2>")
def viewfunction_rule4(var1, var2):
    """Zeigt Varibalen an."""
    print(" - rule4: ", var1, type(var1), var2, type(var2))
    return escape(
        f"Rule 4 mit /<var>/<int:var>. Die gelesenen Variablen lauten {var1} mit dem Typ {type(var1)} und {var2} mit dem Typ {type(var2)}."
    )


# Pathvariabelen auslesen
@app.route("/C/<int:var>")
def viewfunction_rule5(var):
    """Zeigt Varibale an."""
    print(" - rule5: ", var, type(var))
    return escape(
        f"Rule 5 mit /C/<int:var>. Die gelesen Variable vom Typ {type(var)} lautet {var}."
    )


# Pathvariabelen auslesen und potentiell gefährlichen HTML-Code mit exscape entfernen
@app.route("/escape/<path:var>")
def viewfunction_rule6(var):
    """Zeigt Varibale an und entfernt zuvor potentiell gefährlichen HTML-Code mittels escape."""
    print(" - rule6: ", var, type(var))
    return f"Rule 6 - Die gelesene Variable vom Typ {escape(type(var))} ohne Anwendung der Funktion escape ist {var}, mit der Anwendung der Funktion escape ist er {escape(var)}."


if __name__ == "__main__":
    print(app.url_map)
    app.run(host="127.0.0.1", port="5001", debug=True)
