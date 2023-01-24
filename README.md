# Camp2Code

Dieser Branch dient dem Testen der Funktionsfähigkeit einzelner Autos im Rahmen der Kontrolle durch U4I

## Testen der Funktionsfähigkeit

### Komponenten des Autos
Das Auto hat vier Komponenten, welche in unterschiedlicher Art und Weise angesteuert und mit Energie versorgt werden.

|Komponente|Energieversorgung|
|-|-|
Hinterradantrieb |nur durch Akkus
Lenkung | nur durch Akkus
Ultraschallmodul | Akkus order RPi
Infrarotmodul | Akkus oder RPi

Entsprechend können Lenkung und Hinterradantrieb nur im Batteriebetrieb geprüft werden!

### Vorbereitung einer SD-Karte mit Betriebsystem und Software

#### Installation des Raspberry-Pi-Betriebssystem

Für den Betrieb bzw. Test des Autos muss der Raspberry Pi (RPi) mit einem Betriebsystem ausgestattet werden.
Die Erstellung einer solchen Karte ist im Dokument **Anleitung_Projektphase1.pdf Abschnitt 3** beschrieben. 
Die SD-Karte kann dann in den SD-Slot des RPi gesteckt und der RPi im Netz oder Batteriebetrieb gestartet werden.
Wahlweise kann auf RPi remote zu gegriffen werden (siehe Anleitung_Projektphase1.pdf Abschnitt 5).

#### Download des Repositorys
Um diesen Branch dieses Repository auf den RPi zu übertragen
- starten Sie den RPi
- öffen Sie ein Terminal und
- führen Sie die folgende Kommandozeile in einem Ornder Ihrer Wahl aus

> git clone https://gitlab.com/u4i/camp2code.git

Als Resultat steht nun im gewählten Ordner der Unterordner _camp2code_ zur Verfügung.

#### Installation notwendiger Software
Installieren Sie nun alle notwendigen Softwarepakte auf dem RPi, in dem Sie die folgenden Kommandozeilen im Terminal ausführen. 

Update des Betriebsystems
> sudo apt-get update

Python3
> sudo apt-get install python3

NumPy
> pip3 install numpy

(Zu Durchführung eine Funktionstest des Auto müssen nicht alle in der Anleitung_Projektphase1.pdf aufgeführten Softwarepakte installiert werden.)

### Test der Funktionstüchtigkeit eines Auto



### Gesamtinhalt dieses Branches:
- Agende Projektphase 1 (Überblick zur Projektphase)
- Anleitung Projektphase 1 (Anleitung zur Inbetriebnahme des Autos und Softwareinstallation)
- Lastenheft (Beschreibung des Projektauftrages)
- Einführung Git/GitHub 
- Ordner *software* (Pythonfiles, welche durch die Teilnehmer verwendet werden): 
    - basisklassen.py
    - config.json
    - start_after_boot.py
    - greet.py
- Ordner *dash* (Einführung in Dash mit Beispielen): 
    - Slides_Dash.pdf
    - dash_example_1_html.compoents.py
    - dash_example_2_dcc_plotly.py
    - dash_example_3_dcc_with_callbacks.py
    - dash_example_4_dbc_with_callbacks.py
