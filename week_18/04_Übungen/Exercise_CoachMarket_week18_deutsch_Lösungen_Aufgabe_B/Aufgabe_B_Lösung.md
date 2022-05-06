# Lösung zu Aufgabe B: Docker Container aus der Dash App von Woche 17 erstellen

Diese Lösung gibt die Schritte zum lösen der Aufgabe B an.

**1.**: Ordnerstruktur anlegen

In der Lösung wurde ein Ordner app und files angelegt. In app befindet sich das Dockerfile und die requirements.txt Datei. In files befindet sich die app.py Datei.


**2.**: Dockerfile erstellen

**3.**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)


In den Ordner `app` navigieren.

```
docker build -t myappcv .
```

Anzeigen der Images:

```
docker images
```

**4.**: Container lokal deployen

```
docker container run -p 5555:5000 --name myappcv myappcv
```

Bei Bedarf mit -d starten, um den Container detached laufen zu lassen.


Läuft der Container?
```
docker ps
```


**5.**: Webseite auf einem anderen Gerät aufrufen

Über die IP abrufen und anschauen.


**6.**: Docker Container beenden

```
docker container stop myappcv
```