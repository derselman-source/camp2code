# Lösung zu Aufgabe C

Diese Lösung gibt die Schritte zum lösen der Aufgabe an.

**C1**: Flask app aus CM17 starten und mit dem in Flask integrierten Entwicklungsserver kurz testen.
Beenden Sie die App wieder: 

```bash
python app_CM17_solution_exercises_flask.py
```

**C2**: Starten Sie die App mit Gunicorn

In der Beispiellösung aus Coachmarket 17 ist der Template-Ordner standardmäßig auf "templates" gesetzt. Das muss angepasst werden:

```python
app = Flask(__name__, template_folder="templates_inherited")  # Setzen des Ordners für templates, default ist templates
```

Ausführen der App mit Gunicorn
``` bash
gunicorn -w 4 -b 0.0.0.0:3333 app_CM17_solution_exercises_flask:app
```
- gunicorn: Green Unicorn, ein WSGI-HTTP-Server für Python-Anwendungen
- -w 4: Anzahl der Worker-Prozesse auf 4 setzen, für bessere Lastverteilung
- -b 0.0.0.0:3333: Binding-Adresse und Port festlegen (0.0.0.0 für alle IP-Adressen, Port 3333)
- exercises_flask: Name des Python-Moduls, das die Flask-Anwendung enthält
- app: Name der Flask-Anwendungsinstanz innerhalb des Moduls (exercises_flask)

Oft wird noch eine Datei namens wsgi.py als Konfiguration genutzt (in diesem Beispiel nicht). Vorteile:

- Separation von WSGI-Konfiguration und Anwendungscode
- Einfachere Verwaltung und Skalierung der Anwendung
- Einheitlicher Einstiegspunkt für WSGI-Server
- Empfohlen für größere oder komplexere Anwendungen

*Unter Windows:*

``` bash
pip install waitress
```

Dieser Befehl gibt an, dass Waitress die app-Instanz aus dem wsgi-Modul bereitstellen und auf Host 0.0.0.0 und Port 3333 hören soll. In diesem Fall bleibt die wsgi.py-Datei wie zuvor:

``` bash
waitress-serve --listen=0.0.0.0:3333 wsgi:app # Dies ist der Befehl, wie er allgemein verwendet wird um eine Flask-App mit Waitress zu starten. Das läuft so nicht, da die app-Instanz in der Datei app_CM17_solution_exercises_flask.py definiert ist. Daher muss der Befehl angepasst werden:
waitress-serve --listen=0.0.0.0:3333 app_CM17_solution_exercises_flask:app # Das ist der befehltene Befehl, um die Flask-App mit Waitress zu starten.
```


------------------------------------------------------------------------

Der integrierte Entwicklungsserver von Flask ist praktisch, um während der Entwicklung Ihrer Anwendung schnell und einfach einen Server zum Testen bereitzustellen. Dieser Server ist jedoch nicht für den Einsatz in Produktionsumgebungen geeignet. Hier kommen Produktionsserver wie Gunicorn ins Spiel. Einige Vorteile von Gunicorn gegenüber dem eingebauten Flask-Server sind

**Performance**: Gunicorn ist performanter als der eingebaute Flask-Server, da es mehrere Worker-Prozesse unterstützt, die Anfragen parallel bearbeiten können. Dies führt zu einer besseren Skalierbarkeit und Handhabung mehrerer gleichzeitiger Anfragen.

**Stabilität**: Gunicorn wurde speziell für den Einsatz in Produktionsumgebungen entwickelt und bietet eine bessere Stabilität und Fehlerbehandlung als der eingebaute Flask-Server.

**Prozess-Management**: Gunicorn verwaltet die Worker-Prozesse automatisch und startet sie bei Bedarf neu, falls sie abstürzen. Dies stellt sicher, dass Ihre Anwendung immer verfügbar ist, auch wenn einzelne Worker-Prozesse Probleme haben.

**Einbindung mit Reverse-Proxies**: Gunicorn ist so konzipiert, dass es gut mit Reverse-Proxies wie Nginx oder Apache zusammenarbeitet, was in Produktionsumgebungen oft erforderlich ist. Der eingebaute Flask-Server bietet diese Integration nicht.

**Toolbox für die Konfiguration**: Gunicorn bietet viele Konfigurationsoptionen, um den Server an die eigenen Bedürfnisse anzupassen, einschließlich der Anzahl der Worker, Host- und Portbindung, Timeout-Verhalten und vieles mehr.

Insgesamt ist Gunicorn für Produktionsumgebungen eine bessere Wahl als die direkte Verwendung von Flask, da es eine bessere Performance, Stabilität und Skalierbarkeit bietet, während der eingebaute Flask-Server hauptsächlich für Entwicklungs- und Testzwecke gedacht ist.
