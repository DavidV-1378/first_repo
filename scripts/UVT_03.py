name = input("Cum the cheama?").lower().strip()
print(f"{name} se trezeste intr-o camera intunecata")
print(f"In camera se afla un dulap, un geam, o usa si o noptiera")

iesit = False
cheie: bool = False

while iesit != True:

    actiune = input(f"Unde merge {name}?").lower().strip()

    dulap = "In dulap se afla un schelete!"
    geam = "Geamul eset baricadat cu scanduri"
    usa = "Usa este inchuiata"
    noptiera = "Noptiera are doua sertarte: unul de sus, si unul de jos"

    if actiune == "dulap":
        print(dulap)
        break

    if actiune == "geam":
        print(geam)

    if actiune == "usa":
        print(usa)
        if cheie == True:
            print("Usa sa deschis!")
            print(f"{name} a scapat!")
            iesit = True

    if actiune == "noptiera":
        print(noptiera)
        sertar = input(f"Care sertar il deschide {name}?").lower().strip()
        if sertar == "sus":
            print("In sertart se afla un paianjan")
            print("Ai pierdut")
            exit()
        elif sertar == "jos":
            print("In sertarul de jos se afla o cheie!")
            cheie = True 

iesit_2 = False

while iesit_2 != True:
    print(f"{name} iese pe hol...")
    print(f"{name} vede mai multe usi, una in stanga, una in dreapta")
    usa_deschis = input(f"Pe care o deschide {name}?")

    if usa_deschis == "stanga":
        print("Usa se deschide...")
        print("In camera se afla mai multe rafturi")
