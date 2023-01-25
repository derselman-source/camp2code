# Camp2Code

Dieser Branch dient dem Testen der Funktionsfähigkeit einzelner Autos im Rahmen der Kontrolle durch U4I.

## **Testen der Funktionsfähigkeit**
Ziel des Testens der Funktionsfähigkeit ist es die Funktionsfähigkeit der einzelnen Komponenten des Auto zu prüfen. Dazu muss 
- das Auto korrekt zusammengebaut sein, 
- alle Komponenten müssen korrekt angeschlossen sein, 
- der Raspberry Pi benötigt ein funktionstüchtiges Betriebssystem und
- eine spezielle Software muss auf den Raspberry Pi aufgespielt werden, welches prüft, ob einzelne Komponenten korrekt angesprochen werden können bzw. korrekt reagieren. 

In den folgenden Abschnitten werden 
- **A) die Vorbereitung einer SD-Karte mit Betriebssystem und Software**
- **B) Anmerkungen zur Funktion eines Autos**
- **C) die Verwendung des Testprogramms**
- **D) die Durchführung eines Test**

beschrieben. Zusätzlich können im Dokument *Anleitung_Projektphase1.pdf* und *Anleitung_Aufbau_Auto.pdf* verschiedenen Themen detailierter nachgelesen werden.
### **A) Vorbereitung einer SD-Karte mit Betriebssystem und Software**

#### **Installation des Raspberry-Pi-Betriebssystems**

Für den Betrieb bzw. Test des Autos muss der Raspberry Pi (RPi) mit einem Betriebsystem ausgestattet werden.
Die Erstellung einer solchen Karte ist im Dokument **Anleitung_Projektphase1.pdf Abschnitt 3** beschrieben. 
Die SD-Karte kann dann in den SD-Slot des RPi gesteckt und der RPi im Netz- oder Batteriebetrieb gestartet werden.
Wahlweise kann auf RPi *remote* zu gegriffen werden (siehe Anleitung_Projektphase1.pdf Abschnitt 5).

#### **Installation weiterer notwendiger Software**
Installieren Sie nun alle notwendigen Softwarepakte auf dem RPi, indem Sie die folgenden Kommandozeilen im Terminal ausführen. Diese Softwarepakete werden für Ausführung der oben erwähnten Pythonprogramme benötigt.

Update des Betriebsystems
> sudo apt-get update

Installation Python3
> sudo apt-get install python3

Installation NumPy
> pip3 install numpy

(Zur Durchführung der Tests des Auto müssen nicht alle in der Anleitung_Projektphase1.pdf aufgeführten Softwarepakte installiert werden.)

#### **Download des Repositorys**
Das Repository *camp2code* enthält u.a. die Pythonprogramme für die Durchführung der Tests für einzelne Komponenten. Um das Repository auf den RPi zu übertragen
- starten Sie den RPi
- öffen Sie ein Terminal und
- führen Sie die folgende Kommandozeile in einem Ornder Ihrer Wahl aus.

> git clone https://gitlab.com/u4i/camp2code.git

Als Resultat steht nun im gewählten Ordner der Unterordner _camp2code_ zur Verfügung, welche die für das Testen notwendigen Pythonprogramme enthält.

### **B) Anmerkung zur Funktion eines Autos**
Das Auto hat vier Komponenten, welche in unterschiedlicher Art und Weise angesteuert und mit Energie versorgt werden. Im Batteriemodus werden Raspberry Pi (RPi), Hinterrad und Lenkung mit Energie versorgt. Das Ultraschall- und das Infrarotmodul werden über den RPi versorgt. Entsprechend können Lenkung und Hinterradantrieb nur im Batteriebetrieb geprüft werden! Das Ultraschall- und das Infrarotmodul können auch im Netzbetrieb (direkte Stromversorgung des RPi) betrieben werden.

|Komponente|Energieversorgung|
|-|-|
Hinterradantrieb |nur durch Akkus
Lenkung | nur durch Akkus
Ultraschallmodul | Akkus oder Netz
Infrarotmodul | Akkus oder Netz

Um die korrekte Funktion des Autos zu gewährleisten, muss das Auto korrekt aufgebaut und die Kabel korrekt angeschlossen sein. Der korrekte Aufbau ist im Dokument Dokument *Anleitung_Aufbau_Auto.pdf* beschrieben. Der korrekte Anschluss der Kabel kann im Dokument *Anleitung_Aufbau_Auto.pdf* Seite 20-24, oder alternativ *Anleitung_Projektphase1.pdf* Seite 16-19 nachgeschlagen werden.

Zusätzlich werden besitzt jedes einzelen Auto spezielle Konfigurationsparameter, welche in der der Datei *config.json* beschrieben sind und für jedes Auto ermittelt werden. Sie umfassen zu einen die Drehrichtung der Hinterräder (foward_A,forward_B) und einen Offset für den Lenkwinkel (turning_offset). Diese Offset bewirkt, dass das Auto mit dem setzten der Lenkwinkels auf 90° geradeaus fährt. Es stellt ein Lenkwinkeljustierung dar mit welcher der Lenkwinkel um etwas 20 - 30 Grad° korrigiert werden kann.

### **C) Verwendung des Testprogramm**
Um die Testsoftware zu starten, führen Sie die folgenden Kommandozeile im Terminal aus:
> python3 basisklassen.py

Das Programm fordert Sie dann zur Auswahl der zu testenden Komponenten auf. Alternativ kann der jeweilige Programmmodus direkt z.B. mittles
> python3 basisklassen.py --m 3

gestartet werden (Hier beispielhaft der Modus 3 für das Ultraschallmodul.). Mittels
> python3 basisklassen --help

erhalten Sie eine Hilfe.

#### **Die einzelnen Programmmodi**

|Modus|Komponente|Effekt|Anmerkung
|-|-|-|-|
|0||Ausrichtung der Servo der Lenkung auf geradeaus|wird für Montage des Lenkhebels benötigt
|1|Test Hinterräder|Hinterräder drehen sich vorwärts und rückwärts entsprechend der Ausgaben des Programmes. | **Nur im Batteriemodus!** Bei niedrigen Batterieladestand kann die Bewegung unterbleiben! Diese Modus nutzt nicht die für jedes Auto spezifischen Konfigurationsparameter *forward_A* und *forward_B*. Entsprechen können sich die Räder in die falsche Richtung drehen.
|2|Test Vorderräder|Lenkungen entsprechend der Ausgabe des Programms. Erst geradeaus, dann von rechts nach links in kleinen Schritten und final wieder geradeaus|**Nur im Batteriemodus!** Dieser Modus verwendet nicht den Konfigurationsparameter *turning_offset*. Entsprechend kann es zu Abweichungen im Lenkwinkel kommen.
|3|Ultraschallmodul|Ausgabe von 10 Messwerte des Sensors in cm|Sollte etwas im Abstand von 50-100 cm senkrecht auf eine flache Oberfläche zeigen, um hinreichend gut zu funktionieren. Einzelne Fehlerwerte sind akzeptabel.
|4|Infrarotmodul|Ausgabe von 10 mal 5 Messwerten für 5 Sensoren|Die Sensoren messen die Helligkeit. Es sollte für aussreichend Helligkeit gesorgt werden.
|5|Hinter- und Vorderräder| Antrieb und Lenkung unter Verwendung der Konfigurationsparameter in *config.json*| Dieser Modus kann verwendet werden, um die Konfigurationsparameter zu ermitteln.

### **D) Testdurchführung**
Folgend ein Vorschlag für die Durchführung für ein Auto. Die Konfigurationsparameter müssen nicht ermittelt werden.

|Schritt|Beschreibung|Anmerkung|
|-|-|-|
|1|Prüfen des korrekten Aufbau mechanischer Komponenten|siehe Dokument *Anleitung_Aufbau_Auto.pdf*|
|2|Prüfen des korrekten Anschluss aller Kabel|siehe Dokument *Anleitung_Aufbau_Auto.pdf* Seite 20-24, oder alternativ *Anleitung_Projektphase1.pdf* Seite 16-19|
|3|Anschluss von Monitor, Tastatur und Maus|Falls *remote* auf RPI zugegriffen wird entfällt dieser Schritt.
|4|Batterien einlegen|
|5|Einschalten des Batteriebetriebs| 
|6|Prüfungen aller Dioden an den einzlnen Platinen/Modulen|Bei korrekter Stromversorgung müssen an allen einzelnen Platinen Dioden leuchten. (Im Netzbetrieb des RPi ist das nicht der Fall!) Falls eine Diode nicht leuchtet liegt ein Problem mit der Engerieversorgung der jeweiligen Platine vor.
|7|Prüfung der roten Diode am RPi| Die rote Diode am RPi muss durchgegehend leuchten. Falls sie flackert ist die Spannungversorgung des RPi zu gering.
|8|Prüfung der grünen Diode am RPi|Die grüne Diode zeigt den Zugriff auf die SD-Karte an. Während des Bootvorgangs flackert diese grüne Diode entsprechend.
|6|Öffnen eines Terminals 
|7|Prüfung des Hinterradantriebs mittels Testprogramm Modus 1|Die Räder müssen sich nicht zwingend in die richtige Richtung drehen. Die zugehörigen Konfigurationsparameter werden durch die TEilnehmer ermittelt. |
|8|Prüfung der Lenkungmittels Testprogramm Modus 2|Eine auftretenden Abweichung im Lenkwinkel sollte gering sein, sodass sie mittels des Konfigurationsparameters *turning_offset* korrigiert werden kann.
|9|Prüfung des Ultraschallmoduls mittels Testprogramm Modus 3|Sollte etwas im Abstand von 50-100 cm senkrecht auf eine flache Oberfläche zeigen, um hinreichend gut zu funktionieren. Einzelne Fehlerwerte sind akzeptabel. Für größere Entfernungen über 2m dürfen Fehlermeldungen auftreten.|
|10|Prüfung des Infrarotmoduls mittels Testprogramm Modus 4|Die Sensoren messen die Helligkeit. Es sollte für aussreichend Helligkeit gesorgt werden. Es empfiehlt sich ein helles Blattpapier mit einem dunkelen etwas 1 bis 2 cm breitem Streifen unter dem Sensor entlang zu bewegen. Entpsrechend soltten die Messwerte variieren.

#### **Bekannte Fehler**

|Fehlerquelle| Wirkung|
|-|-|
|defekte Platine ROBOTS HATS| verschiedenen Platinen werden nicht mit Strom versorgt, Lenkung und Antrieb funtionieren garnicht
|rote Diode am RPi flackert|Es gibt ein Problem mit der Spannung, welche durch die Batterien bereitgestellt werden.|
|Lenkung beweggt sich, aber nicht richtig|Lenkstange falsch montiert, Kipphebel auf Servo zeigt in falsche Richtung|
|Lenkung bewegt sich, aber in eine Richtung wird nicht der volle volle Lenkwinkel erreicht.| Kipphebel wurde falsch montiert (*siehe auch Anleitung_Aufbau_Auto.pdf*).

## **Gesamtinhalt dieses Branches**:
- *Agenda_Projektphase_1.pdf* (Überblick zur Projektphase)
- *Anleitung_Projektphase_1.pdf* (Anleitung zur Inbetriebnahme des Autos und Softwareinstallation)
- *Anleitung_Aufbau_Auto.pdf* (Anleitung zum Aufbau des Modellautos)
- *Lastenheft_Projektphase_1.pdf* (Beschreibung des Projektauftrages)
- *Einführung_Git_GitHub.pdf* 
- Ordner *software* (Pythonfiles, welche durch die Teilnehmer verwendet werden): 
    - basisklassen.py
    - config.json
    - start_after_boot.py
    - greet.py
- Ordner *dash* (Einführung für Dash mit Beispielen): 
    - Slides_Dash.pdf
    - dash_example_1_html.compoents.py
    - dash_example_2_dcc_plotly.py
    - dash_example_3_dcc_with_callbacks.py
    - dash_example_4_dbc_with_callbacks.py
