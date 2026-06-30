# -*- coding: utf-8 -*-
"""
Created on Tue Apr 14 09:56:32 2026

@author: Peter
"""

# Recap if statment

name = input("Bitte Name eingeben:")
if name == "Terborg":
    print("Hallo Chris Terborg")
elif name == "Guggenberger":
    print("Hey Nico Guggenberger")
else:
    print("Hallo Herr/Frau", name)

# Projekt
telefonbuch = {"Trick": "+49 123",
               "Track": "(0)135",
               "Tick":  "03245"}

name= input("Bitte Name eingeben:")
phone= input("Bitte Telefonnr. eingeben:")
telefonbuch[name]=phone
del telefonbuch["Trick"]

# Aufgabe:
# Projekt anpassen, dass Auswahlfunktion gegeben ist
# 1.) ein neuer Name und Telefonnummer hinzufügen
# 2.) ein Name/Kontakt löschen
# 3.) ein Name suchen und Telefonnr angeben
# 4.) das ganze Telefonbuch ausgeben
telefonbuch = {"Trick": "+49 123",
               "Track": "(0)135",
               "Tick":  "03245"}
print("Herzlich Willkommen")
print("Wählen Sie:")
print("1 - für neuen Kontakt")
print("2 - Kontakt löschen")
print("3 - Telefonnummer suchen")
print("4 - Telefonbuch ausgeben")
wahl = input("Auswahl:")
if wahl=="1":
    name= input("Bitte Name eingeben:")
    phone= input("Bitte Telefonnr. eingeben:")
    telefonbuch[name]=phone
elif wahl == "2":
    name= input("Bitte Name eingeben:")
    del telefonbuch[name]
elif wahl == "3":
    name= input("Bitte Name eingeben:")
    print(name, "hat Nummer:", telefonbuch[name])
elif wahl == "4":
    print(telefonbuch)
else:
    print("Fehler Auswahl von 1-4")


# Schleifen

# While Schleife
# index = 0
# while BEDINGUNG:
#     TUE ETWAS
#     index = index+1

a = 0
while a < 5:
    print(a)
    a = a+1
print("ende") # <-ausserhalb der Schleife


# Task:
# Fragen Sie den Benutzer nach dem Alter
# Lassen Sie so lange das Alter eingeben
# bis Sie eine Zahl zwischen 0 und 120 haben

alter = -1

while alter<0 or alter>120:
    alter = int(input("Alter:"))


# Fibonacci-Zahlen
# jede Zahl ist die Summe der beiden vorangegangenen
# Zahlen, 1,1,2,3,5,8,13,...

a = 0
b = 1

# alle Fibonacci-Zahlen unter 100
while b<100:
    print(b)
    bneu = a + b
    a = b
    b = bneu

# Task:
# Was ist das Ergebnis von 0+1+2+3...+99+100=?
gesamt = 0
a = 0
while a <= 100:
    print(a)
    gesamt = gesamt+a
    a = a+1

print("Total:",gesamt)


# For Schleife
# for index in Iterierbares_Objekt:
#    tue etwas

for i in [0,1,2,3,4]:
    print(i)

satz = "Heute lern ich Python programmieren"
woerter = satz.split()
for w in woerter:
    print("'", w,"' Länge: ", len(w))


# range
for i in range(10): # list-> [0,1,...,9]
    print(i)

# range(start, end, schrittweite)
for i in range(-10,110,30):
    print(i)

# Task:
# Geben Sie alle geraden Zahlen von 0 bis 10 aus
for a in range(0,11,2):
    print(a)

for a in range(0,11):
    if a%2==0:
        print(a)

# Task:
# Berechnen Sie nochmal 0+1+2+...+100=?
# mit der For Schleife

gesamt = 0
for a in range(0,101):
    gesamt = gesamt + a
print("Ergebins", gesamt)


# break -> unterbricht Schleife
i = 0
while True: # unendlich Schleife
    print(i)
    i = i+1
    if i > 5:
        break # Schleifenende

# continue -> springt in nächste Iteration

for num in range(0,7):
    if num%2 == 0:
        print(num, "ist gerade")
        continue # nächste Iteration
    print(num, "ist ungerade")


# Primzahlen

n = 101
prim = True
for x in range(2,n):
    if n%x == 0:
        #print(n, "ist keine Primzahl, da")
        print(n//x, "*",x,"=",n)
        prim = False
        break

if prim:
    print(n,"ist eine Primzahl")
else:
    print(n,"ist keine Primzahl")


# Task:
# Geben Sie alle Primzahlen unter 100 aus.
# Tipp: Verwenden Sie den Code von oben

prim_list = []
for n in range(2,101):
    prim = True
    for x in range(2,n):
        if n%x == 0:
            #print(n//x, "*",x,"=",n)
            prim = False
            break

    if prim:
        print(n,"ist eine Primzahl")
        prim_list.append(n)
#    else:
#        print(n,"ist keine Primzahl")


print(prim_list)


# Iterieren
meine_liste = ["Tim", "Tina", "Tom"]
for n in meine_liste:
    print(n)

mein_woerterbuch = {"a":1, "b":2, "c":3}
for w in mein_woerterbuch:
    print(w, "hat Wert", mein_woerterbuch[w])

mein_set = {"x","y","z"}
for s in mein_set:
    print(s)

# Task:
# Erstellen Sie eine Funktion fakultaet(n)
# Berechnen Sie damit 5! = 5*4*3*2*1


def fakultaet(n):
    ergebnis = 1
    for i in range(1,n+1):
        ergebnis = ergebnis * i
    return ergebnis

fakultaet(52)

