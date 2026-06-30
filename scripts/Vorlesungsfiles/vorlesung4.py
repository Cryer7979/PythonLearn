# -*- coding: utf-8 -*-
"""
Created on Tue Apr 28 09:52:38 2026

@author: Peter
"""


import mein_modul

print(mein_modul.meinMinimum(2,1,5))

# Task:
# Fügen Sie die Funktion
# meinMaximum in die Datei mein_modul.py


# Aufruf hier:
print(mein_modul.meinMaximum(2,1,5))


# PAKETE
# Pakete installieren über Anaconda Prompt
# pip install [PAKETNAME]

# numpy/                    # Paketname
#       fft.py              # Fast-Fourier Transform
#       linalg.py           # linear algebra
#       matlib.py           # matrix berechnung
#       random.py           # random sampling
#           rand()          # Zufallszahl 0-1
#           randint()       # ganzzahlige Zufallszahl
#           shuffle()       # Stichproben ziehen

# 3 möglichkeiten zum Aufruf von Funktionen
# from PAKET.MODUL import FUNK
from numpy.random import rand
print(rand())

# import PAKET
import numpy
print(numpy.random.rand())

# import PAKET.MODUL as ABKÜRZUNG
import numpy.random as r
print(r.rand())

# Task:
# Importieren Sie auf verschiedene Weise
# das Paket numpy.random.randint(a,b)
# und rufen Sie es auf

from numpy.random import randint
print(randint(0,10))
import numpy
print(numpy.random.randint(0,10))
import numpy.random as r
print(r.randint(0,10))

# Task:
# Erstellen Sie ein Spiel
# Der Computer wählt eine zufällige Zahl von 0-10
# Der Benutzer muss so lange raten bis
# die Zahl korrekt erraten wurde.
# Der Computer gibt immer aus, ob die gewählte
# Zahl kleiner oder größer ist.


# 1. zufällige Zahl wählen
# 2. Schleife
# 3. Input
# 4. Input mit Zahl vergleichen
# 5. Ausgabe ob korrekte Zahl oder nicht

import numpy as np
cp = np.random.randint(0,11)
# print(cp)

user = -1 # falscher Startwert um Schleife zu starten
while user!=cp:
    user = int(input("Tipp:"))
    print(user)

    if cp == user:
        print("GEWONNEN")
    elif cp>user:
        print("zu klein!")
    else:
        print("zu groß!")


# HILFREICHE PAKETE
# FORMATED STRINGS

year = 2026
event = "Wahl"
print(f"Das Ergebnis der {event} im Jahr {year}")
print("Ergebnis {} in {}".format(event,year))

# 3 Möglichkeiten mit .format
print("{} in {}".format(event,year))  # Reihenfolge
print("{1} in {0}".format(event,year))  # Position
print("{v1} in {v2}".format(v2=event,v1=year)) # Name

# Ausgaben formattieren
# {:f} Fließkommazahl
# {:%} Prozentzahl
# {:<} linksbündig
# {:>} rechtsbündig
# {:^} zentriert
# {:2.1%} 2 Stellen vor Komma und eine dahinter%

ja = 4
nein = 6
print("{:2} dafür {:2.1%}".format(ja,ja/(ja+nein)))

liste = ["Alexander", "Janny", "Mia"]
for l in liste:
    print(l, "ist da.")

# etwas strukturierter
for l in liste:
    print("{:>9} ist da".format(l))

# PROJEKT
# 1.) Passen Sie das Projekt so an,
# dass die Optionen in Funktionen
# ausgelagert werden.
# 2.) Ausgabe in Schritt 4
# entsprechend formatieren.

telefonbuch = {"Trick": "+49 123",
               "Track": "(0)135",
               "Tick":  "03245"}

def suchen(phoneBook):
    print("Person suchen")
    name = input("Name:")
    if name in phoneBook:
        print(name,"hat die Nr.:", phoneBook[name])
    else:
        print("nicht gefunden")

def hinzufuegen(phoneBook):
    print("Person hinzufügen")
    name = input("Name:")
    phone = input("Telefon:")
    phoneBook[name]=phone
    return phoneBook

def loeschen(phoneBook):
    print("Person loeschen")
    name = input("Name:")
    if name in phoneBook:
        del phoneBook[name]
    return phoneBook

def anzeigen(phoneBook):
    for k,v in phoneBook.items():
        print("{:10} hat Nr {:10}".format(k,v))


while True:
    print("############")
    print("Bitte auswählen:")
    print("0: Programm beenden")
    print("1: Person hinzufügen")
    print("2: Person entfernen")
    print("3: Person suchen")
    print("4: alle Personen anzeigen")

    x = input("Wahl:")
    if x == "1":
        telefonbuch=hinzufuegen(telefonbuch)
    elif x == "2":
        telefonbuch=loeschen(telefonbuch)
    elif x == "3":
        suchen(telefonbuch)
    elif x == "4":
        anzeigen(telefonbuch)
    elif x == "0":
        break
    else:
        print("keine gültig Auswahl")


# Regular Expressions (import re)
# Identifier:
# \d Zahl
# \D alles außer Zahl
# \s Leerzeichen (space)
# \w für Buchstaben
# \W alles außer Buchstaben
# \b Platz um Wort (bound, bsp ., Leerzeichen)
# Modifier
# {x,y} Zahl von x bis y
# + mindestens einmal
# ? höchtens einmal
# $ ende eines Strings
# ^ Anfang eines Strings
# | entweder oder
# [] im Intervall
# {x} x-Mal

# Beispiel E-Mail
import re
text = """
E-Mailadresse max.muster@bsp.de und
mia.maier@domain.de.
"""
# r"" -> raw string
pattern=r"\b[A-Za-z.-]+@[A-Za-z]+\.[A-Za-z]{2,}\b"
matches = re.findall(pattern, text)
if matches:
    print("E-Mails:", matches)

# Beispiel Telefonnummer im Format XXX-XXX-XXXX
text = "Meine Nummer 123-456-7890. Bitte anrufen"
pattern = r"\b\d{3}-\d{3}-\d{4}\b"
matches = re.findall(pattern, text)
if matches:
    print("Nummer:", matches)

# Beispiel html
text = "<p>Dies ist ein <strong>Text</strong></p>"
pattern = r"<.*?>" #.jedes Zeichen, *mehrere Vorkommen
matches = re.findall(pattern, text)
if matches:
    print("HTML-Tags:", matches)

# Task:
# Suchen Sie die Alter der Personen
text = "Mia ist 20 und Alex 22 Jahre alt"
pattern = r"\b\d{1,3}\b"
matches = re.findall(pattern, text)
if matches:
    print("Alter:", matches)

# RECHNEN
import math
liste = [1,2,3,4]
print("Summe von", liste, "=", math.fsum(liste))
print("Produkt von", liste, "=", math.prod(liste))

# standard trigonometrische Funktionen
print(math.sin(2*math.pi)) # ungefähr 0
print(math.cos(2*math.pi)) # ungefähr 0
print(math.exp(1))         # 2.71
print(math.log(math.exp(2))) # 2
print(math.log(1024,2))    # 10.0

# fehlende Wert = not a number = nan
x = float("nan")
print("Fehlender Wert?", math.isnan(x))
# unendlich = infinity = inf
x = float("inf")
print("Unendlich?", math.isinf(x))

# Task:
# Filtern Sie die richtigen Werte aus der Liste

liste = [1,2, None, 4,float("nan"),5]
liste2 = [x for x in liste if x != None] # ohne None
liste3 = [x for x in liste2 if not math.isnan(x)] # ohne NaN
print(liste3)

# RANDOM
import random
print(random.choice(["Schere","Stein","Papier"]))
print(random.sample(range(10),5)) # ohne Zurücklegen
print(random.randrange(6)) # 0-5 raus
print(random.random())     # Zufallszahl von 0-1

# Task:
# Erstellen Sie das Spiel Schere Stein Papier
# gegen den Computer.

pc = random.choice(["R", "P", "S"])
user = input("Wähle R/P/S:")

if pc==user:
    print("Unentschieden!")
elif (user=="S" and pc=="P") or \
(user=="R" and pc=="S") or  \
(user=="P" and pc=="R"):
    print("Du hast gewonnen!")
else:
    print("Du hast verloren!")

print("Du:",user, "vs. PC:",pc)
