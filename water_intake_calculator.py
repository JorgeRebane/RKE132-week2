""" Arstid soovitavad juua päevas 2 liitrit vett.
Kirjuta programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on. Oletame, et üks klaas = 250 ml.
Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet:
Kui protsent < 50: väljasta: „Joo rohkem vett, keha vajab seda!“
Kui protsent < 100: väljasta: „Tubli, jätka samas vaimus!“
Kui protsent ≥ 100: väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“
 """
#Algus
#Küsi kasutajalt, mitu klaasi vett ta on joonud
#Eeesmärk
goal = 2000
#Küsime klaaside arvu
water = int(input("Tere mitu klaasi vett sa oled täna joonud? Üks klaas on 250ml."))
#Teisaldame klaasid ml
intake = water*250
#Arvutame kui palju eesmärgist on täidetud
percent =(intake/goal)*100

print(f"{percent}%")
if percent < 50:
    print("Joo rohkem vett, su keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
elif percent >= 100:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
