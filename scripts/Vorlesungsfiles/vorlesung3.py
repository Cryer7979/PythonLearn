# -*- coding: utf-8 -*-
"""
Spyder-Editor

Dies ist eine temporäre Skriptdatei.
"""

# 5*4*3*2*1

erg = 1
for i in range(1,6):
    erg = erg * i

print(erg)

# List comprehension
# [FUNC(element) for element in LISTE]

vec = [-4,-2,0,3,5]
print("Original", vec)

print("Verdoppeln", [2*x for x in vec])
print("ohne negative", [x for x in vec if x>=0])
print("betrag", [abs(x) for x in vec])

# ähnlich bei Wörterbüchern

print("Wörterbuch", {x:x**2 for x in range(6)})

wurf = [(x,y) for x in range(1,7) for y in range(1,7) if x!=y]
print(wurf)
print(len(wurf), "Möglichkeiten")

# Task:
# Erstellen Sie eine Liste der Quadratzahlen 0^2,1^2,2^2,...10^2
print([x**2 for x in range(11)])

# Projekt
# Setzen Sie das bisherige Projekt in eine Schleife die
# beendet wird, wenn der Benutzer "0" angibt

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
        print("Person hinzufügen")
    elif x == "2":
        print("Person entfernen")
    elif x == "3":
        print("Person suchen")
    elif x == "4":
        print("Personen anzeigen")
    elif x == "0":
        break
    else:
        print("keine gültig Auswahl")

# FUNKTIONEN

def hallo():
    """meine erste Funktion wird
    hier dokumentiert"""
    print("Guten Tag")

hallo() # <- aufruf

def meineSumme(x,y):
    return x+y # Rückgabewert

erg = meineSumme(3,5)
print("Ergebnis:",erg)

# Task:
# Erstellen Sie die Funktion istPrimzahl(x)
# welche Ihnen zurückgibt ob die Funktion eine Primzahl ist oder nicht

def istPrimzahl(x):
    for n in range(2,x):
        if x%n==0:
            return False
    return True

print(istPrimzahl(15))

# Liste als Rückgabewert

def fib(n):
    fib_liste = []
    a,b = 0,1
    while b<=n:
        fib_liste.append(b)
        a,b = b, a+b
    return fib_liste

print(fib(100))

# Standardwerte
def div(zaehler,nenner=1):
    quotient = zaehler / nenner
    return quotient

print(div(1,2))

print(div(5))

# Task:
# Erstellen Sie eine Funktion begruessen(gruss),
# welcher den String gruss ausgibt
# falls nichts übergeben wird, soll "Hallo" ausgegeben werden

def begruessen(gruss="Hallo"):
    print(gruss)

begruessen("guten Tag") # guten Tag
begruessen() # Hallo

# Postional vs. Keyword Argument
def satz(subj, verb, obj):
    print(subj, verb, obj)

satz("Peter", "lernt", "Python") # Postional
satz(obj="den Ball", verb="wirft", subj="Peter") # Keyword

# Task:
# Erstellen Sie erneut die Funktion bmi(groesse, gewicht)
# welche Gewicht/Größe^2 zurückgibt
# Rufen Sie die Funktion mit Keyword Argumenten auf

def bmi(groesse, gewicht):
    return round(gewicht/groesse**2,1)

print(bmi(gewicht=80,groesse=1.70))

# Mehrere positionale Argumente über * (achtung keine Muliplikation)
def berechne_summe(*args):
    mySum = 0
    for x in args:
        mySum=mySum+x
    return mySum

print(berechne_summe(1,2,5,9,10))

# Mehrere Keyword Argumente über ** (Achtung keine Potenz)
def bsp_keyword(**kwargs):
    print("kwargs", kwargs)
    for i in kwargs:
        print("Argument", i, "mit Wert", kwargs[i])

bsp_keyword(a=1,b=2,c=3)

# Task:
# Erstellen Sie eine Funktion die mir das Minimum zurückgibt

# angenommen erste Zahl ist die kleinste
# Schleife über alle Elemente:
# vergleiche die akutell kleinste Zahl mit dem Element
# falls aktuelles Element neue kleinste Zahl gefunden

def meinMin(*args):
    m = args[0]
    for e in args:
        if e<m:
            m=e
    return m

print(meinMin(5,7,1,9))