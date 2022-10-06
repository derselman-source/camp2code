import datetime


class Vehicle():
    def __init__(self, leistung) -> None:
        self._leistung = leistung


class Car(object):
    # constructor, hier muss ein self stehen. Innerhalb der Klasse wird das self als Parameter übergeben, damit die Methode aufgerufen werden kann.
    def __init__(self, modellname, marke, year) -> None:
        # _ ist ein "private" Membervariable, d.h. nur innerhalb der Klasse verwendet werden soll (jedoch ist es nur formal festgelegt). Dadurch ist die Zugehörigkeit klar.
        # Zugriff auf das Objekt selbst über self.
        self._modellname = modellname
        self._marke = marke
        self._year = year

    # Bis hier her ist das eine reine Daten Container Klasse. Jedoch besitzten Klassen Methoden, die auf die Daten zugreifen und eine Logik beinhalten.

    def display(self) -> str:
        return f"{self._marke}-{self._modellname}: {self._year}"

    def __str__(self) -> str:
        return f"{self._marke}-{self._modellname}: {self._year}"

    @property
    def age(self) -> int:
        todayyear = datetime.date.today().year
        return todayyear - self._year

# vs_golf = Car("Golf", "Volkswagen", "2018")
# print(vs_golf.__modellname)


class Motorcycle(Vehicle):
    def __init__(self, modellname, marke, year, leistung) -> None:
        super().__init__(leistung)
        # oder
        # super()._leistung = leistung
        self._modellname = modellname
        self._marke = marke
        self._year = year
