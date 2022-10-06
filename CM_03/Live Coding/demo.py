class Calculator:
    @staticmethod
    def sum(a: int, b: int) -> int:
        return a + b

    @staticmethod
    def sub(a: int, b: int) -> int:
        return a - b


print(Calculator.sum(4, 2))


class Person:
    def __init__(self, vorname, nachname):
        self._vorname = vorname
        self._nachname = nachname

    @classmethod
    def fromString(cls, string):
        v, n = string.split(",")
        return cls(v, n)


hans = Person("Hans", "Muster")
peter = Person.fromString("Peter,Müller")
