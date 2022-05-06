# Lösung zu Aufgabe C (optional): Erstellen einer ausführbaren Datei

Diese Datei gibt die Schritte zum lösen der Aufgabe C an.

**C1**: Erstellen Sie je nach genutzen Betriebssystem eine Executable für eine Python App. 


In den Ordner `app/files` navigieren.

```
pyinstaller --onefile app.py
```

**C2**: Eine solche  Executable kann schließlich geteilt und auf anderen Geräten ausgeführt werden.

Ausführen und testen.

**C3**: Was fällt an der Datei auf?

Sehr große Datei, weil der Python-Interpreter und alle importierten Module in der ausführbaren Datei enthalten sind.

