# Lösung zu Aufgabe C: Docker Container aus der Dash App von Woche 17 erstellen

Diese Lösung gibt die Schritte zum lösen der Aufgabe an.

**1**: Passende Ordnerstruktur anlegen und notwendige Dateien vorbereiten (Python Files, templates, etc.)

In der Lösung wurde ein Ordner app und files angelegt. In app befindet sich das Dockerfile und die requirements.txt Datei. In files befindet sich die app_CM17_solution_exercises_flask.py Datei und alle notwendigen weiteren.


**2.**: Dockerfile schreiben

siehe Dockerfile in der Lösung.

**3.**: Image erzeugen (Nicht auf duckerhub.com veröffentlichen, sondern lokal nutzen!)


In den Ordner `app` navigieren.

```
docker build -t image_d .
```

Anzeigen der Images:

```
docker images
```

**4.**: Container lokal deployen

```
docker container run -it -p 8000:4444 --name container_d image_d
```


Bei Bedarf mit -d starten, um den Container detached laufen zu lassen.


Läuft der Container?
```
docker ps
```


**5.**: Webseite auf einem anderen Gerät aufrufen

Über die IP abrufen und anschauen.

**6.**: Kopieren des Files datamodel.json aus dem Container

Kopieren des Files datamodel.json in das aktuelle Verzeichnis.

```
cd ..
docker container cp container_d:/root/datamodel.json .
```

**7.**: Docker Container beenden

```
docker container stop container_d
```
