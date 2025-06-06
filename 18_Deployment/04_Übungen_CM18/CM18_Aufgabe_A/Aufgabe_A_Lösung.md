# Lösung zu Aufgabe A: Docker Container mit vorgegebener Flask App erstellen

Diese Lösung gibt die Schritte zum lösen der Aufgabe A an.

**A1**: Ordnerstruktur anlegen

In der Lösung wurde ein Ordner app angelegt. In app befindet sich das Dockerfile, die requirements.txt Datei und die app.py Datei.


**A2**: Anpassen der Python Datei so, dass sie auch außerhalb des Raspberry Pi's abgerufen werden kann.

Es wurden noch host und port angegeben.
```
    app.run(host="0.0.0.0", port=5000)
```

**A3**: Dockerfile erstellen

Das Dockerfile enthält Kommentare für die Erklärung der Schritte.

**A4**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)

In den Ordner `app` navigieren.

```
docker build -t myapp .
```
| Teil           | Bedeutung                                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `docker build` | Startet den Build-Prozess, um ein Docker-Image zu erstellen.                                                             |
| `-t myapp`     | Gibt dem Image einen **Namen** (`myapp`). Das `-t` steht für „tag“.                                                      |
| `.`            | Der **Build-Kontext**: Das ist das aktuelle Verzeichnis (enthält z. B. das `Dockerfile`, `app/`, `requirements/`, etc.). |


Anzeigen der Images:

```
docker images
```

**A5**: Container lokal deployen


```
docker container run -d -p 5555:5000 --name myapp myapp
```
| Teil                   | Bedeutung                                                                                                               |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `docker container run` | Startet einen neuen Container.                                                                                          |
| `-d`                   | „Detached Mode“ – Container läuft im Hintergrund (kein Terminal-Bindung).                                               |
| `-p 5555:5000`         | Port-Weiterleitung: <br>Port **5555** auf dem Host wird an Port **5000** im Container weitergeleitet.                   |
| `--name myapp`         | Gibt dem Container den Namen `myapp` (zur späteren Referenz, z. B. `docker stop myapp`).                                |
| `myapp`                | Das Image, aus dem der Container gestartet wird (du musst es vorher gebaut haben, z. B. per `docker build -t myapp .`). |

Läuft der Container?
```
docker ps
```

**A6**: Webseite auf einem anderen Gerät aufrufen

Über die IP abrufen und anschauen im Browser. (0.0.0.0:5555)

**A7**: Kopieren des Files app.py aus dem Container

Kopieren des Files app.py in das aktuelle Verzeichnis.

```
cd ..
docker container cp myapp:/root/app.py .
```

**A8**: Docker Container stoppen

```
docker container stop myapp
```
