# Lösung zu Aufgabe D (optional): Deployen einer App auf einer Platform as a Service (PaaS)


## In diesem Fall nicht notwendig, aber üblich
```
pip3 install virtualenv
python3 -m venv venv_name
source venv_name/bin/activate
```
Navigieren Sie zum Ordner mit den Dateien.

Alle notwendigen Pakete Installieren und die Anwendung starten, ob alles richtig funktioniert.

Requirements speichern in einer Datei requirements.txt:
```
pip3 freeze > requirements.txt
```

## **D1**: Erstellen von weiteren Dateien


`runtime.txt` für die Python Version.

Spezielles `Procfile` für das Heroku Deployment. 


## **D2**: Loggen Sie sich in Heroku ein

Wenn Sie es noch nicht getan haben, melden Sie sich bei Ihrem Heroku-Konto an und folgen Sie den Anweisungen, um einen neuen öffentlichen SSH-Schlüssel zu erstellen.

```heroku login```


## **D3**: Git-Repository lokal erstellen

### Neues Repository erstellen

Erstellen Sie ein neues Git-Repository
Initialisieren Sie ein Git-Repository in einem neuen oder bestehenden Verzeichnis

```cd mein-projekt/```

```git init```

```heroku git:remote -a heroku-app-name```

### Existierendes Repository hinzufügen

```heroku git:remote -a heroku-app-name```

## **D4**: Heroku-Deployment: Push des Repositorys auf heroku.com

Übertragen Sie Ihren Code in das Repository und stellen Sie ihn mit Git auf Heroku bereit.


```bash
git add .
git commit -m "Initial commit"
git push heroku master
```

Dadurch wird die App erstellt. Man kann nun auf die Webseite gehen und die Seite anschauen.

