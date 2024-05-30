# Bespiellösung CM17
# Nutzt als Templateordner '/templates_inherited'

from flask import Flask, render_template, abort, redirect, url_for, jsonify, request
import datamodel as dm
from datetime import datetime
import requests

print(dir(dm))
print(dm.MyListDB)
db = dm.MyListDB(filename_json="datamodel.json")

# ------------------
# App als Lösung des Coach Markets 17
# ------------------

app = Flask(
    __name__, template_folder="templates_inherited_solution"
)  # Setzen des Ordners für templates, default ist templates


# Datum und Uhrzeit werden als einfache Variablen übergeben
# Links mit url_for
@app.route("/")
def start():
    print(f" - /")
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start.html", date=date, time=time)


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewertet
# Links mit url_for
@app.route("/entries")
def entries():
    print(f" - /entries", len(db))
    db.refresh()
    """Anzeige des Inhaltes einer Liste"""
    return render_template("template_entries.html", entries=db)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
# Links werden mittel url_for auf View-Funktinoen gesetzt
# Links auf vorheriges und nächstes Element mittels Addition/Subtraktion mit Jinja-Variablen
# Verwendung von Jinja-IF
@app.route("/entry/<int:index>")
def entry(index):
    print(f" - /entry: {index}")
    db.refresh()
    """Anzeige des Inhaltes eines Dictionaries als Element einer Liste
    und Links für nächsten und vorherigen Eintrag"""
    try:
        return render_template(
            "template_entry.html", entry=db[index], index=index, max_index=len(db) - 1
        )
    except IndexError:
        abort(404)  # HTTP-Error: Not found!
        # Alternative könnte man hier auf entries redirecten ;-)


# nicht Teil der urspünglichen Aufgabe
@app.route("/entry/")
def entry_():
    """Redirect für nicht existierenden Eintrag"""
    return redirect(url_for("entries"))


# -------------
# erweiterte App mit den Lösungen des Coach Market 17
# -------------

# Aufgabe: Übermittelung und Empfang von Daten mittels der HTTP-Methode POST


@app.route("/new_entry", methods=["GET", "POST"])
def new_entry():
    if request.method == "GET":
        return render_template("template_new_entry.html")
    else:  # "POST"
        db.refresh()
        form = (
            request.form
        )  # request.form erlaubt den Zugriff auf den Inhalt des Formulars
        name = form["name"]
        familyname = form["familyname"]
        food = form["food"]
        new_entry = {"name": name, "familyname": familyname, "food": food}
        db.append(new_entry)
        # Alternative kompakte Schreibweise
        """  db.append(
            dict(request.form)
        )  """
        db.save_to_file()
        print(f" - /new_entry: {new_entry}")
        return redirect(url_for("entry", index=len(db) - 1))


# Aufgabe: Löschen eines Eintrag
# Der HTML-Tag Form kann nicht in allen HTML-Versionen die Methode DELETE verwenden!
@app.route("/remove_entry/<int:index>", methods=["GET", "POST"])
def remove_entry(index):
    """Anzeige des Inhaltes eines Dictionaries als Element einer Liste
    und Links für nächsten und vorherigen Eintrag"""
    db.refresh()
    if request.method == "GET":
        try:
            return render_template(
                "template_remove_entry.html",
                entry=db[index],
                index=index,
                max_index=len(db) - 1,
            )
        except IndexError:
            abort(404)  # HTTP-Error: Not found!
            # Alternativ könnte man hier auf entries redirecten ;-)
    elif request.method == "POST":
        print(f" - /remove_entry: {index}")
        db.delete_by_index(index)
        db.save_to_file()
        return redirect(url_for("entries"))
    else:
        pass


# Aufgabe: Einbinden einer Web-API-Abfrage in eine App


@app.route("/jokes")
def jokes():
    res = requests.get(
        f"https://v2.jokeapi.dev/joke/Any?blacklistFlags=religious,racist,sexist,explicit&type=single"
    )
    print(f" - /jokes: {res}")
    if res.status_code == 200:
        joke = res.json()["joke"]
        return render_template("template_joke.html", joke=joke)
    else:
        return render_template(
            "template_joke.html", joke=f"FEHLER mit Statuscode {res.status_code}"
        )


if __name__ == "__main__":
    # Alternative um template_folder zu setzen
    # app.template_folder = "templates_inherited"
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
