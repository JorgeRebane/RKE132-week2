""" Kirjuta programm, mis küsib kasutajalt tema perekonnanime ja sugu (vali „m“ või „n“).
Programm tervitab kasutajat vastavalt soole:
Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“ """

#Algus
#Küsi kasutajalt eesnimi ja perekonnanime
first_name = input("Tere, sisesta oma eesnimi!")
last_name = input("Sisesta perekonnanimi.")
sugu = input("Sisesta sugu(Mees = m/Naine = n/Muu = x)?")

#Kontrollime kasutaja sugu
#Mees
if sugu == "m":
    print(f"Tervist, härra {last_name}!")
#Naine
elif sugu == "n":
    print(f"Tervist, proua {last_name}!")
#Muu
else:
    print(f"Tere tulemast, {last_name}! (Sugu ei olegi tähtis).")
