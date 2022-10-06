from car import Car, Motorcycle

vw_golf = Car("Golf", "Volkswagen", 2018)
audi_a4 = Car("A4", "Audi", 2010)

autolist = []
autolist.append(vw_golf)
autolist.append(audi_a4)

print(vw_golf.display())
print(vw_golf)

print("------------------------------------------------------------")

# Methodenaufruf eines Objektes
print(f"Alter des Autos: {vw_golf.age} Jahre")
print(f"Alter des Autos: {audi_a4.age} Jahre")

bike = Motorcycle("Honda", "Yamaha", "2019", "250")
