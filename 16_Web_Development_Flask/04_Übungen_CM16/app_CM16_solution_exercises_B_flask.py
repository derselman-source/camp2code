from flask import Flask, url_for, abort, redirect, jsonify
from datetime import datetime

# import datamodel as dm

# print(dir(dm))
# print(dm.MyListDB)
# db = dm.MyListDB(filename_json = 'datamodel.json') # Laden der Dantenbank

app = Flask(__name__)


@app.route("/")
def route():
    return "Willkommen zur Musterlösung des Aufgabenblocks B - Flask."


# Aufgabe B3
# Beispiel: String als Rückgabewert der View-Funktion mit "dynamischem" Inhalt
@app.route("/date")
def viewfunction_date():
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    print(" - /date", date, time)
    return f"Willkommen. Heute ist der {date}. Es ist {time} Uhr."


# Aufgabe B4
# Beispiel: View-Funktion zählt Anzahl der Aufrufe
counter = 0


@app.route("/viewcounter")
def viewfunction_viewcounter():
    global counter
    counter += 1
    print(" - /viewcounter:", counter)
    return f"Die Anzahl der Aufrufe dieser URL seit dem Start der Applikation ist {counter}."


# Aufgabe B6
# Beispiel: nur Integer als Pathvariabelen auslesen
# -> Falls das angefragt Element nicht existiert, tritt im Programm die Ausnahme IndexError auf
elements = ["Milch", "Käse", "Brot"]


@app.route("/list_/<int:index>")
def viewfunction_list_(index):
    """Abfrage und Anzeige eines Eintrages"""
    element = elements[index]
    print(" - /list_", index, element)
    return f"Das Element mit dem Index {index} der Liste ist {element}."


# Beispiel: nur Integer als Pathvariabelen auslesen und serverseitig Fehler abfangen
# -> Falls das angefragt Element nicht existiert, tritt im Programm die Ausnahme IndexError auf
# -> Der IndexError wird abgefangen und es wird ein HTTP-Error 404 (Not Found) mittels flask.abort an den Client gesendet.


@app.route("/list/<int:index>")
def viewfunction_list(index):
    """Abfrage und Anzeige eines Eintrages"""
    try:
        element = elements[index]
        print(" - /list", index, element)
        return f"Das Element mit dem Index {index} der Liste ist {element}."
    except IndexError:
        abort(404)


# Aufgabe B8
# Beispiel: Verwendung des HTML-Element für einen Link
# -> Der Rückgabewert der View-Funktion wird als HTML interpretiert.


@app.route("/links")
def viewfunction_links():
    """Links"""
    ep1 = url_for("viewfunction_date")
    ep2 = url_for("static", filename="Flask-logo.png")
    ep3 = url_for("viewfunction_list", index=1)
    eps = [ep1, ep2, ep3]
    print(" - /links")
    return_string = "<br>".join([f"Ein Link zu <a href='{ep}'>{ep}</a>." for ep in eps])
    return return_string


# Alternative allgemeinere Lösung. Sie erzeugt Links für alle Einträge in db.
@app.route("/links2")
def viewfunction_links2():
    """Links 2"""
    ep1 = url_for("viewfunction_date")
    ep2 = url_for("static", filename="Flask-logo.png")
    ep3_list = [url_for("viewfunction_list", index=i) for i in range(len(elements))]
    eps = [ep1, ep2] + ep3_list
    print(" - /links")
    return_string = "<br>".join([f"Ein Link zu <a href='{ep}'>{ep}</a>." for ep in eps])
    return return_string


# Aufgabe B9
# Beispiel: nur Integer als Pathvariabelen auslesen und serverseitig Fehler abfangen
# -> Falls das angefragt Element nicht existiert, tritt im Programm die Ausnahme IndexError auf
# -> Der IndexError wird abgefangen und die Anfrage wird an den View viewfunction_list2 weitergeleitet.


@app.route("/list2/<int:index>")
def viewfunction_list2(index):
    """Abfrage und Anzeige eines Eintrages"""
    try:
        element = elements[index]
        print(" - /list2", index, element)
        return f"Das Element mit dem Index {index} der Liste ist {element}."
    except IndexError:
        return redirect(url_for("viewfunction_links"))


# gemischte Aufgaben Block D (optional)
app.config["JSON_AS_ASCII"] = False  #


@app.route("/api/list/<int:index>")
def viewfunction_apt_list(index):
    """Abfrage und Anzeige eines Eintrages"""
    try:
        element = elements[index]
        print(" - /api/list/<int>", index, element)
        return {"element": element}
    except IndexError:
        abort(404)


@app.route("/api/list")
def viewfunction_api_list_all():
    """Abfrage und Anzeige eines Eintrages"""
    print(" - /api/list", elements)
    return jsonify(elements)


if __name__ == "__main__":
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
