# Übungsaufgaben
# Coach Market: Selbstlernphase 3 - Woche 18

## Übersicht

Ziel der Übungsaufgaben dieser Woche ist es, eine Dash-App zu deployen. 

**Hinweis**: Um Docker zu installieren, bitte den Installationsanweisungen weiter unten folgen. 

Wir werden die folgenden Aufgabenblöcke bearbeiten: 

**A: Docker Container mit vorgegebener Flask App erstellen**

**B: Docker Container aus der Dash App von Woche 17 erstellen**

**C (optional): Erstellen einer ausführbaren Datei**

**D (optional): Deployen einer App auf einer Platform as a Service (PaaS)**


## Installation von Docker auf dem Pi

### Installation:

```bash
curl -sSL https://get.docker.com | sh
```

In der aktuellen Docker Version am Raspberry Pi wird eine aktuelle Version von libseccomp2 benötigt.

```bash
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys 04EE7237B7D453EC 648ACFD622F3D138
echo "deb http://deb.debian.org/debian buster-backports main" | sudo tee -a /etc/apt/sources.list.d/buster-backports.list
sudo apt update
sudo apt install -t buster-backports libseccomp2
```

Nun den Pi neustarten.


### Normalen User hinzufügen

```bash
sudo usermod -aG docker pi
newgrp docker
```

### Überprüfen:

```bash
docker version
docker info
```

Docker ist startklar! Auftretende Warnungen bei `docker info` können ignoriert werden.

# Aufgabe A: Docker Container mit vorgegebener Flask App erstellen

### Erstellen Sie einen Docker Container aus einem Python File mit folgenden Inhalten:

```python
from flask import Flask, url_for, request

app = Flask(__name__)


@app.route("/")
def hello():
    return f"""<h4 style='color:black'>Bitte deinen Namen eingeben:</h4>
    <form method="POST">
    <input name="text">
    <input type="submit">
    </form>
    <a href="{url_for("about")}">about</a>
    """


@app.route('/', methods=['POST'])
def my_form_post():
    text = request.form['text']
    processed_text = ''.join(e for e in text if e.isalnum())
    return hello_name(processed_text)


@app.route("/hello/<name>")
def hello_name(name):
    return f"Hallo {name}"


@app.route("/about")
def about():
    return "<h1 style='color:blue'>About!</h1>"


if __name__ == "__main__":
    app.run()

```

## Vorgehen auf dem Raspberry Pi

**A1**: Ordnerstruktur anlegen. 
Wechseln Sie in das Verzeichnis mit dem Befehl `cd`

**A2**: Anpassen der Python Datei so, dass sie auch außerhalb des Raspberry Pi's abgerufen werden kann.

**A3**: Dockerfile erstellen

**A4**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)

**A5**: Container lokal deployen

**A6**: Webseite auf einem anderen Gerät aufrufen

**A7**: Kopieren des Files app.py aus dem Container
Wechseln Sie dazu das Verzeichnis.

**A8**: Docker Container stoppen


# Aufgabe B: Docker Container aus der Dash App von Woche 17 erstellen

**B1**: Erstellen Sie aus der App von Woche 17 ein Container.


Vorgehen wie in Aufgabe 1, jeodch die Dash App aus Woche 17 nutzen. 

Tipp: Es ist hilfreich einen debian-based Container zu erstellen, um Tesseract zu installieren (`apt-get install tesseract-ocr`).

# Aufgabe C (optional): Erstellen einer ausführbaren Datei

Das Ziel der Aufgabe ist das Erstellen einer einzelnen ausführbaren Datei aus einer der beiden Dash Apps.

Hinweis: In Python gibt es verschiedene Möglichkeiten ein Executable zu erstellen. pyinstaller ist sehr üblich und lässt sich sowohl unter Windows als auch unter Linux nutzen.
https://pyinstaller.org/en/stable/usage.html
Hilfreich ist unter anderem der Flag `--onefile`


**C1**: Erstellen Sie je nach genutzen Betriebssystem eine Executable für eine Python App. 

**C2**: Eine solche  Executable kann schließlich geteilt und auf anderen Geräten ausgeführt werden.

**C3**: Was fällt an der Datei auf?


# Aufgabe D (optional): Deployen einer App auf einer Platform as a Service (PaaS)

Unterschied zwischen Heroku und AWS
Heroku: Platform as a Service (PaaS), basiert auf AWS.
AWS: Infrastructure as a Service (IaaS)

Das Ziel der Aufgabe ist das Deployen der App aus Aufgabe 1 auf heroku.com mittels git-push jedoch ohne Dockerfile. Für diese Aufgabe wird ein kostenloser Heroku Account benötigt.


**D1**: Erstellen von weiteren Dateien

Erstellen Sie dafür ein requirements.txt (es wird auch das Paket [gunicorn](https://gunicorn.org/) benötigt), ein `Procfile` (Textdatei ohne Endung) und eine runtime.txt Datei.

Inhalt von `Procfile`:
```
web: gunicorn app:app
```

Das Procfile ist eine Textdatei namens `Procfile`, die sich im Stammverzeichnis der Anwendung befindet und die Prozesstypen in einer Anwendung auflistet. Diese Datei ist üblichweseise nicht notwendig, sondern wird nur für das Heroku Deployment benötigt.

**D2**: Loggen Sie sich in Heroku ein

**D3**: Git-Repository lokal erstellen

**D4**: Heroku-Deployment: Push des Repositorys auf heroku.com

Stellen Sie Ihre Anwendung bereit und öffnen Sie die erstellte Webseite.





















# Aufgabe 5 (optional)


# Deployen Sie die App aus Aufgabe 1 auf heroku.com mittels Docker


Deployment auf Heroku: https://www.heroku.com/

Installation der Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli#install-the-heroku-cli



docker buildx ls
sudo apt-get install -y qemu qemu-user-static
docker buildx ls


```bash
wget https://cli-assets.heroku.com/heroku-linux-arm.tar.gz
mkdir -p /usr/local/lib /usr/local/bin
sudo tar -xvzf heroku-linux-arm.tar.gz -C /usr/local/lib
sudo ln -s /usr/local/lib/heroku/bin/heroku /usr/local/bin/heroku
heroku update
```





















































# Aufgabe 6 (optional)

Deployment auf duckerhub.com?
## Deployen Sie die App aus Aufgabe 1 auf duckerhub.com

1. Nutzen Sie das Dockerfile aus Aufgabe 1
2. Deployen Sie das Dockerfile auf duckerhub.com

