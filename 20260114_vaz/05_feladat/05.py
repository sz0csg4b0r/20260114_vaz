import random


szamok = []
listaMeret = 10


# függvény definíció
def feltolt(lista, elemszam):
    for i in range(elemszam):
        lista.append(random.randint(1,100))
    print("A lista feltöltve: ", lista)
    print("A generált számok összege: ", sum(lista) )
   


# függvény hívás
feltolt(szamok, listaMeret )