import random

szamok = []

listaMerete = int(input("Hány számot szeretnél a listába? "))


def feltolt(listaMerete):
    szam = 0
    for i in range(listaMerete):
        szam = random.randint(1,100)
        szamok.append(szam)
    return szamok



feltolt(listaMerete)
print(szamok)
