# Übungsaufgaben

# Coach Market 18 - Deployment

## Übersicht

Ziel der Übungsaufgaben dieser Woche ist es, eine Dash-App zu deployen.

**Hinweis**: Um Docker zu installieren, bitte den Installationsanweisungen weiter unten folgen.

Wir werden die folgenden Aufgabenblöcke bearbeiten:

**A: Docker Container mit vorgegebener Flask App erstellen**

**B: Erstellen einer ausführbaren Datei mit PyInstaller**

**C: Flask App per Gunicorn deployen**

**D (optional): Flask App per Docker und Gunicorn deployen**

<!-- **E (optional): Docker Container aus der Dash App von Woche 17 erstellen** -->

------------------------------------------------------------------------

## Installation von Docker auf dem Pi

### Installation:

``` bash
curl -sSL https://get.docker.com | sh
```

In der aktuellen Docker Version am Raspberry Pi wird eine aktuelle Version von libseccomp2 benötigt.

``` bash
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 04EE7237B7D453EC 648ACFD622F3D138
echo "deb http://deb.debian.org/debian buster-backports main" | sudo tee -a /etc/apt/sources.list.d/buster-backports.list
sudo apt update
sudo apt install -t buster-backports libseccomp2
```

Nun den Pi neustarten.

### Normalen User hinzufügen, um ohne Sudo Befehle ausführen zu können

Username auf dem Raspberry: "pi"

``` bash
sudo usermod -aG docker pi
newgrp docker
```

### Überprüfen:

``` bash
docker version
docker info
```

Docker ist startklar! Auftretende Warnungen bei `docker info` können ignoriert werden.

------------------------------------------------------------------------

# **A**: Docker Container mit vorgegebener Flask App erstellen

### Erstellen Sie einen Docker Container aus einem Python File mit folgenden Inhalten:

``` python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def route():
    return "Hallo Welt!"


if __name__ == "__main__":
    print("Anfrage erhalten!")
    app.run(host="0.0.0.0")
```

## Vorgehen

Das gesammte vorgehen kann auch in der Präsentation nachvollzogen werden.

**A1**: Anpassen der Python Datei so, dass sie auch außerhalb des Raspberry Pi's abgerufen werden kann. Tipp: Gewünschten Port in der App angeben.

**A2**: Ordnerstruktur anlegen. Wechseln Sie in das Verzeichnis mit dem Befehl `cd`

**A3**: Dockerfile erstellen

Verwenden Sie für die Installation von Flask die folgenden Pakete.
```         
Flask== 2.1.1
Werkzeug == 2.2.2
```

**A4**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)

**A5**: Container lokal deployen

**A6**: Webseite auf einem anderen Gerät aufrufen

**A7**: Kopieren des Files app.py aus dem Container Wechseln Sie dazu das Verzeichnis.

**A8**: Docker Container stoppen

------------------------------------------------------------------------

# **B**: Erstellen einer ausführbaren Datei mit PyInstaller

Das Ziel der Aufgabe ist das Erstellen einer einzelnen ausführbaren Datei aus einer der beiden Dash Apps.

Hinweis: In Python gibt es verschiedene Möglichkeiten ein Executable zu erstellen. PyInstaller ist sehr üblich und lässt sich sowohl unter Windows als auch unter Linux nutzen (https://pyinstaller.org/en/stable/usage.html). 

Wichtig: PyInstaller erstellt ausführbare Dateien für das Betriebssystem, auf dem Sie arbeiten. Wenn Sie also auf einem Windows-Rechner arbeiten wird eine .exe Datei erstellt. Mit PyInstaller ist es nicht möglich Betriebssystem-übergreifend ausführbare Dateien zu erstellen!

Hilfreich ist unter anderem der Flag `--onefile`, damit nur eine Datei erstellt wird, die ausgeführt werden kann.

Installation:

```         
pip3 install pyinstaller
```

**B1**: Erstellen Sie je nach genutzen Betriebssystem eine Executable für eine Python App.

**B2**: Eine solche Executable kann schließlich geteilt und auf anderen Geräten ausgeführt werden.

**B3**: Warum ist die Executable größer als das Python File?

------------------------------------------------------------------------

# **C** Flask App per Gunicorn deployen

In dieser Aufgabe soll Ihre Flask-Webapplikation aus dem Coachmarket 17 mittel Gunicorn verwendet werden. Alternativ können sie auch die Beispiellösung aus dem Coachmarket 17 verwenden. Gunicorn steht nur unter Linux zur Verfügung für diese Aufgabe müssen Sie daher zwingend den Raspberry Pi verwenden.

**C1**: Starten Sie die App mit dem in Flask integrierten Entwicklungsserver, um sie zu testen. 

**C2**: Starten Sie die App mit Gunicorn. Passen Sie die App nach Bedarf noch an!

Gunicorn (Abkürzung für Green Unicorn) ist ein Python WSGI (Web Server Gateway Interface) HTTP-Server, der bei der Verwaltung und Ausführung mehrerer Worker-Prozesse hilft, um eingehende Anfragen von Web-Clients zu bearbeiten. Er stellt sicher, dass die Flask-Anwendung immer läuft und mehrere Anfragen gleichzeitig bearbeiten kann.

Dokumentation für Gunicorn: https://docs.gunicorn.org/en/stable/run.html Gunicorn + Flask: https://flask.palletsprojects.com/en/2.3.x/deploying/gunicorn/



## Einige Informationen zu Gunicorn

Warum Gunicorn? 
Gunicorn wird empfohlen, da der integrierte Flask-Entwicklungsserver nicht für Produktionsumgebungen geeignet ist. Gunicorn bietet eine bessere Performance und Skalierbarkeit, da es mehrere Anfragen gleichzeitig verarbeiten kann.

------------------------------------------------------------------------
# **D (optional)** Flask App per Docker und Gunicorn deployen

Gunicorn kann unter Windows in Kombination mit Docker genutzt werden.

## Vorgehen

**D1**: Passende Ordnerstruktur anlegen und notwendige Dateien vorbereiten (Python Files, templates, json, etc.)

**D2**: Dockerfile schreiben Erstellen Sie ein Dockerfile: Erstellen Sie ein Dockerfile, um Ihre Flask-Anwendung innerhalb eines Docker-Containers zu bauen. Stellen Sie sicher, dass die erforderlichen Abhängigkeiten und Pakete installiert sind. Exponieren Sie den Port: Legen Sie in Ihrem Dockerfile den Port fest, auf dem Ihre Flask-Anwendung ausgeführt wird, indem Sie das EXPOSE-Schlüsselwort verwenden.

Starten Sie den Gunicorn-Server: Starten Sie den Gunicorn-Server innerhalb des Docker-Containers, indem Sie das entsprechende CMD- oder ENTRYPOINT-Schlüsselwort im Dockerfile verwenden.

**D3**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)

**D4**: Container lokal deployen

Starten Sie den Docker-Container: Verwenden Sie den docker run-Befehl, um den Docker-Container mit Ihrer Flask-Anwendung und dem Gunicorn-Server zu starten.

**D5**: Webseite auf einem anderen Gerät aufrufen

**D6**: Kopieren des Files datamodel.json aus dem Container

**D7**: Docker Container stoppen

`Good To Know: Wenn Ihre Flask-Anwendung sehr stark frequentiert wird, kann es sinnvoll sein, Nginx als Reverse-Proxy-Server vor dem Gunicorn-Server einzusetzen, um die Last auf mehrere Server zu verteilen und die Anwendung abzusichern. In diesem Fall müssen Sie jedoch zusätzliche Schritte unternehmen, um Nginx innerhalb des Docker-Containers auszuführen.`
