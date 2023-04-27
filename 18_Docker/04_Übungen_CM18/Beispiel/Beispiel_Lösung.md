# Lösung zur Beispiel Aufgabe: Docker Container mit vorgegebener Flask App erstellen

Diese Lösung gibt die Schritte zum lösen der Beispiel Aufgabe an.

**1**: Ordnerstruktur anlegen

In der Lösung wurde ein Ordner app und files angelegt. In app befindet sich das Dockerfile und die requirements.txt und die example.py Datei.


**2**: Anpassen der Python Datei so, dass sie auch außerhalb des Raspberry Pi's abgerufen werden kann.

Es wurden noch host und port angegeben.
```
    app.run(host="0.0.0.0", port=5000)

```

**3**: Dockerfile erstellen

Das Dockerfile enthält Kommentare für die Erklärung der Schritte.

**4**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)

In den Ordner `app` navigieren.

```
docker build -t example_image .
```

Anzeigen der Images:

```
docker images
```

**5**: Container lokal deployen


```
docker container run -d -p 5555:5000 --name example_container example_image
```

Läuft der Container?
```
docker ps
```

**6**: Webseite auf einem anderen Gerät aufrufen

Über die IP abrufen und anschauen: http://127.0.0.1:5555/

**7**: Kopieren des Files app.py aus dem Container

Kopieren des Files app.py in das aktuelle Verzeichnis.

```
cd ..
docker container cp example_container:/root/app.py .
```

**8**: Docker Container beenden

```
docker container stop example_container
```
