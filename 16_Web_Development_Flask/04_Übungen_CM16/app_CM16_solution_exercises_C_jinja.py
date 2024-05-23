from flask import Flask, render_template, abort, redirect, url_for
import datamodel as dm
from datetime import datetime

print(dir(dm))
print(dm.MyListDB)
db = dm.MyListDB(
    filename_json=r"16_Web_Development_Flask\04_Übungen_CM16\datamodel.json"
)  # Passe deinen Pfad entsprechend an

app = Flask(
    __name__, template_folder="templates_solution"
)  # Setzen des Ordners für templates, default ist templates


# Teillösungen/Zwischenlösungen für einige Endpunkte
# ------------
# Datum und Uhrzeit werden als einfache Variablen übergeben
# keine Links
@app.route("/start1")
def start1():
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start1.html", date=date, time=time)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
# keine Links
@app.route("/entry1/<int:index>")
def entry1(index):
    """Anzeige des Inhaltes eines Dictionaries als Element einer Liste"""
    try:
        return render_template("template_entry1.html", entry=db[index], index=index)
    except IndexError:
        abort(404)  # HTTP-Error: Not found!


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewertet
# keine Links
@app.route("/entries1")
def entries1():
    """Anzeige des Inhaltes einer Liste"""
    return render_template("template_entries1.html", entries=db)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
# Links werden mittel url_for auf View-Funktionen gesetzt
# Links auf vorheriges und nächstes Element mittels Addition/Subtraktion mit Jinja-Variablen
# Die Links verweisen für die Seiten des ersten und des letzten Elemente teilweise auf nicht existierende Einträge -> HTTP-Error: not found (siehe auch /entry)
@app.route("/entry2/<int:index>")
def entry2(index):
    """Anzeige des Inhaltes eines Dictionaries als Element einer Liste
    und Links für nächsten und vorherigen Eintrag"""
    try:
        return render_template("template_entry2.html", entry=db[index], index=index)
    except IndexError:
        abort(404)  # HTTP-Error: Not found!


# ------------------
# Eigentliche App
# ------------------
# Datum und Uhrzeit werden als einfache Variablen übergeben
# Links mit url_for
@app.route("/")
def start():
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start.html", date=date, time=time)


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewerte
# Links mit url_for
@app.route("/entries")
def entries():
    """Anzeige des Inhaltes einer Liste"""
    return render_template("template_entries.html", entries=db)


# Eintrag wird als Dictionary übergeben und im Jinja-Template als Dictionary abgefragt
# Links werden mittel url_for auf View-Funktinoen gesetzt
# Links auf vorheriges und nächstes Element mittels Addition/Subtraktion mit Jinja-Variablen
# Verwendung von Jinja-IF
@app.route("/entry/<int:index>")
def entry(index):
    """Anzeige des Inhaltes eines Dictionaries als Element einer Liste
    und Links für nächsten und vorherigen Eintrag"""
    try:
        return render_template(
            "template_entry.html", entry=db[index], index=index, max_index=len(db) - 1
        )
    except IndexError:
        abort(404)  # HTTP-Error: Not found!
        # Alternative könnte man hier auf entries redirecten ;-)


# Nicht Teil der Aufgabe
@app.route("/entry/")
def entry_():
    """Redirect für nicht existierenden Eintrag"""
    return redirect(url_for("entries"))


if __name__ == "__main__":
    # app.template_folder = "templates_solution"
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
