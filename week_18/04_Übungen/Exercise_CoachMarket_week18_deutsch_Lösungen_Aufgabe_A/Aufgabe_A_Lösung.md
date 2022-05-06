# Lösung zu Aufgabe A: Docker Container mit vorgegebener Flask App erstellen

Diese Lösung gibt die Schritte zum lösen der Aufgabe A an.

**A1**: Ordnerstruktur anlegen

In der Lösung wurde ein Ordner app und files angelegt. In app befindet sich das Dockerfile und die requirements.txt Datei. In files befindet sich die app.py Datei.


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

Anzeigen der Images:

```
docker images
```

**A5**: Container lokal deployen


```
docker container run -d -p 5555:5000 --name myapp myapp
```

Läuft der Container?
```
docker ps
```

**A6**: Webseite auf einem anderen Gerät aufrufen

Über die IP abrufen und anschauen.

**A7**: Kopieren des Files app.py aus dem Container

Kopieren des Files app.py in das aktuelle Verzeichnis.

```
cd ..
docker container cp myapp:/root/app.py .
```

**A8**: Docker Container beenden

```
docker container stop myapp
```