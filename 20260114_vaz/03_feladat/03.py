import random

szamok = []

listaMerete = int(input("Hány számot szeretnél a listába? "))

def feltolt(listaMerete):
    szam = 0
    for i in range(listaMerete):
        szam = random.randint(1,100)
        szamok.append(szam)
    szamok.sort()
    return szamok

feltolt(listaMerete)
print(szamok)
print("A lista legkisebb eleme: ", szamok[0])
print(f'A lista legnagyobb eleme: {szamok[-1]}')
