# %%
class Person:
    """A class person
    """

    def __init__(self, name, lastname):
        """Init Method

        Args:
            name (_type_): name der Person
            lastname (_type_): Nachname der Person
        """
        self._name = name
        self._lastname = lastname


peter = Person("Peter", "Peter")
print(peter)

# %%
# @classmethod


class Person:
    def __init__(self, name, lastname):
        self._name = name
        self._lastname = lastname

    def random_method(self):
        print(self)

    @classmethod
    def from_string(cls, string):
        """Alternativer Konstruktor, der ein Objekt der Klasse Person erstellt.

        Args:
            string (str): String für das generieren des Objekts, in form von "Vorname Nachname"

        Returns:
            _type_: Objekt der Klasse Person
        """
        name, lastname = string.split(" ")
        return cls(name, lastname)


peter = Person("Peter", "Peter")
peter.random_method()

hans = Person.from_string("Hans Müller")

print(hans)

# %%
# @staticmethod


class Calculator:

    @staticmethod
    def sum(a: int, b: int) -> int:
        return a + b


print(Calculator.sum(4, 2))

# %%


class Animal():

    def __init__(self, name):
        self.name = name

    def sound(self):
        print(f"{self.name} *makes generic sound*")


class Dog(Animal):

    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def sound(self):
        print("*make woof*")


class CantFly(Animal):

    def __init__(self, name):
        self.power = "no fly"
        super().__init__(name)
        print(self.name, "Cant fly")


class CantSwim(Animal):

    def __init__(self, name):
        self.power = "no swim"
        super().__init__(name)
        print(self.name, "Cant swim")


class Cat(CantFly, CantSwim):

    def __init__(self, name):
        super().__init__(name)
        print("A cat called", self.name)


# %%


if __name__ == '__main__':
    print("ist main file", __name__)
    leo = Cat("Leo")
    leo.sound()
    print(leo.power)

    amy = Dog("Amy", "Labrador")
    print(amy.name)
    amy.sound()

    elep = Animal("Elephant")
    elep.sound()

else:
    print("not main file", __name__)

# %%

i = 1
print(type(i))

# %%


def print_args(a, b, *args):
    print(a, b, args)
    for item in args:
        print(item)


print_args(1, 241, 412, 431, 1421)

# %%


def print_args(*args, **kwargs):
    print(args, kwargs)
    # for item in kwargs:
    # print(item)


print_args(1, 41, c=412, d=431, e=1421)

# %%


def add_some(a=2, b=2):
    print(a+b)


add_some(b=1, a=2)

# %%

numer_list = [1, 24, 3215, 32, 564, 64, 3]
print(*numer_list)

#%%
i = 1

print(f"{i}")