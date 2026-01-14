import random

szamok = []

listaMerete = int(input("Hány számot szeretnél a listába?"))

def feltolt(listaMerete):
    szam = 0
    for i in range(listaMerete):
        szam = random.randint(1,100)
        szamok.append(szam)
    return szamok

#10-elemet hozunk létre a számokban
feltolt(listaMerete)
lista_a = szamok[:]

#Leürítjük a szamok listat
szamok = []
listaMerete = int(input("Hány számot szeretnél a listába?"))

#5-elemet hozunk létre a számokban
feltolt(listaMerete)
lista_b = szamok[:]

lista_c = lista_a + lista_b
#növekvő sorrend
lista_c.sort()
#csökkenő (előtte növekvőbe rendezzük)
lista_c.reverse()

print(lista_c)