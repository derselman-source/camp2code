# Beispielösung App CM16 Aufgabenblock C letzte Aufgabe

from flask import Flask, render_template, abort, redirect, url_for
import datamodel as dm
from datetime import datetime

####################
# Web-Applikation
# BeispielLösung des Coachmarkets 16 Aufgabegabenblock C letzte Aufgabe
# Diese App kann im Coachmarket CM17 alternativ zur eigenen Lösung erweitert werden.
####################

print(dir(dm))
print(dm.MyListDB)
db = dm.MyListDB(filename_json="datamodel.json")

app = Flask(
    __name__, template_folder="templates"
)  # Setzen des Ordners für templates, default ist templates


# Datum und Uhrzeit werden als einfache Variablen übergeben
# Links mit url_for
@app.route("/")
def start():
    """Startseite: Anzeige des aktuellen Datums und der Uhrzeit."""
    date = datetime.now().strftime("%Y/%m/%d")
    time = datetime.now().strftime("%H:%M:%S")
    return render_template("template_start.html", date=date, time=time)


# Daten werden Template als Liste übergeben und dort mittels Jinja-Schleifen ausgewertet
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


# Eigentlich nicht Teil der Aufgabe
@app.route("/entry/")
def entry_():
    """Redirect"""
    return redirect(url_for("entries"))


if __name__ == "__main__":
    print("DATA:")
    print(db)
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5000", debug=True)
