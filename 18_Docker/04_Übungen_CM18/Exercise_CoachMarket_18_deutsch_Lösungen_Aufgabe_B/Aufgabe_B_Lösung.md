# Lösung zu Aufgabe B: Erstellen einer ausführbaren Datei

Diese Datei gibt die Schritte zum lösen der Aufgabe an.

**B1**: Erstellen Sie je nach genutzen Betriebssystem eine Executable für eine Python App. 

In den Ordner `app/files` navigieren.

```
pyinstaller --onefile app.py
```

**B2**: Eine solche  Executable kann schließlich geteilt und auf anderen Geräten ausgeführt werden.

Ausführen und testen.

**B3**: Warum ist die Executable größer als das Python File?

Sehr große Datei, weil der Python-Interpreter und alle importierten Module in der ausführbaren Datei enthalten sind.

