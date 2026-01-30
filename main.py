""" Kirjutame koos programmi, mis kirjutab kasutajalt, mis päev on homme(tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi.
Kasutaja sisestab ühe sõna:
"tööpäev"
või "puhkepäev"
Kui sisestus on "tööpäev", siis kuvatakse ekraanile tekst:
Ma lähen magama, head ööd!
Kui sisestus on "puhkepäev", siis kuvatakse ekraanile tekst:
Veel üks osa Netflixist! """

#Alusta programmi.
#"Mis päev on homme? (tööpäev/puhkepäev)"
#Salvesta vastus muutjuasse day.
#Kui day on võrde sõnaga "tööpäev", siis "Ma lähen magama, head ööd"
#Kui day on võrdne "puhkepäev", siis Netflix
#Kui väärtus ei ole õige, siis väljastatakse "Vale väärtus!"
""" 
day = input("Mis päev on homme?(tööpäev/puhkepäev):")

if day == "tööpäev": 
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev":
    print("Veel üks osa Netflixist!")
else:
    print("Vale väärtus")
     """
""" #Finantsnõustaja
print("Tere tulemast programmi 'Finantsnõustaja'")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

money = int(input("Kui palju raha sul praegu on?"))

if money < 2500:
    print("Sul ei ole piisavalt raha, ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("Palju õnne, saad osta endale uue Iphone 17 pro sularahas!")
else:
    print("Saad osta endale Iphone 17 Pro ja jääb veel raha üle ka!") """


#Sammulugeja
#Eesmärk iga päev 10000 sammu

goal = 10000
step = int(input("Kui palju samme oled sa täna teinud?"))

percent = (step/goal)*100

print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli oled peaaegu kohal!")
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled eesmärgi täitnud!")
