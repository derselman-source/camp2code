from flask import Flask, render_template, request
import datamodel as dm
from datetime import datetime

# Laden der Datenbank
print(dir(dm))
print(dm.MyListDB)
db = dm.MyListDB(filename_json=r"datamodel.json")  # Pfad ggf. anpassen

app = Flask(
    __name__, template_folder="templates"
)  # Setzen des Ordners für templates, default ist templates


# Datum und Uhrzeit werden als einfache Variablen übergeben
@app.route("/")
def start():
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start.html", date=date, time=time)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
@app.route("/entry/<int:index>")
def entry(index):
    """Anzeige des Inhaltes des Datenbankeintrags mit dem Index index"""
    return render_template(
        "template_entry.html", entry=db[index], index=index, max_index=len(db) - 1
    )


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewertet
@app.route("/entries")
def entries():
    """Anzeige des Inhaltes der Datenbank"""
    return render_template("template_entries.html", entries=db)


# Verwendung des Objektes flask.request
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
        new_last_index = len(db) - 1
        return render_template(
            "template_entry.html",
            entry=db[new_last_index],
            index=new_last_index,
            max_index=new_last_index,
        )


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
        # Hier wird die Liste aller Einträge zurückgegeben
        return render_template("template_entries.html", entries=db)
    else:
        pass  # nicht erreichbar


if __name__ == "__main__":
    app.template_folder = (
        "templates"  # Alternatives Setzen des Ordners für die Templates
    )
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
