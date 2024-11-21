from flask import Flask, render_template, request, redirect, url_for, abort
import datamodel as dm
from datetime import datetime

print(dir(dm))
print(dm.MyListDB)
db = dm.MyListDB(filename_json=r"datamodel.json")  # Pfad ggf. anpassen

app = Flask(
    __name__, template_folder="templates_inherited"
)  # Setzen des Ordners für templates, default ist templates
# Alternative Möglichkeit siehe main


# Datum und Uhrzeit werden als einfache Variablen übergeben
@app.route("/")
def start():
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start.html", date=date, time=time)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
# Falls der Eintrag nicht existiert wird der HTTP-Error 404 ausgelöst
@app.route("/entry/<int:index>")
def entry(index):
    """Anzeige des Inhaltes des Datenbankeintrags mit dem Index index"""
    try:
        return render_template(
            "template_entry.html", entry=db[index], index=index, max_index=len(db) - 1
        )
    except IndexError:
        abort(404)  # HTTP-Error 404: Not found!
        # Alternative könnte man hier auf entries redirecten ;-)


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewertet
@app.route("/entries")
def entries():
    """Anzeige des Inhaltes der Datenbank"""
    return render_template("template_entries.html", entries=db)


# Verwendung des Objektes flask.request und redirect
@app.route("/new_entry", methods=["GET", "POST"])
def new_entry():
    """Anlegen eines neuen Datenbankeintrags am Ende der Liste der DB"""
    if (
        request.method == "GET"
    ):  # request erlaubt den Zugriff auf die Methode des Requests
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
        # Redirect unter Verwendung von redirect und url_for auf den Entpunkt, der den neuen Eintrag darstellt
        return redirect(url_for("entry", index=len(db) - 1))


# Verwendung des Objektes flask.request und redirect
@app.route("/remove_entry/<int:index>", methods=["GET", "POST"])
def remove_entry(index):
    """Anzeige des Inhaltes des Datenbankeintrags mit dem Index index und Löschen mit POST"""
    db.refresh()
    if request.method == "GET":
        return render_template(
            "template_remove_entry.html",
            entry=db[index],
            index=index,
            max_index=len(db) - 1,
        )
    elif request.method == "POST":
        db.delete_by_index(index)
        db.save_to_file()
        # Redirect unter Verwendung von redirect und url_for auf den Endpunkt entries
        return redirect(url_for("entries", entries=db))
    else:
        pass  # nicht erreichbar


# Redirect für diesen Endpunkt
@app.route("/entry/")
def entry_():
    """Redirect aud entries"""
    return redirect(url_for("entries"))


if __name__ == "__main__":
    # app.template_folder = "templates_inherited"
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
