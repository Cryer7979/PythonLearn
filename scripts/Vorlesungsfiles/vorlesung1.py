# -*- coding: utf-8 -*-
# Vorlesung 1

# Datenstrukturen
# Listen (lists): Auflistung verschiedener Werte
# Wörterbücher (dictionary): Liste mit Schlüssel/Wert
# Mengen (sets): ungeordnete Liste eindeutiger Elemente

# Listen
# eckige Klammer und Komma getrennt
quadrate = [1,4,9,16,25]

print(quadrate[0]) # erstes Element
print(quadrate[-1]) # letzte Element
print(quadrate[0:3]) # ersten 3 Element

quadrate[0]=1000
quadrate.append(36) # füge 36 am Ende hinzu
print(quadrate)

buchstaben = ["P", "Q", "R", "C"]
buchstaben.append("D")
buchstaben.pop(0) # löscht ersten Buchstaben
buchstaben[0:2]=["A", "B"]
print(buchstaben) # A,B,C,D

# Liste löschen
buchstaben[:] = []
print(buchstaben)

# verschachtelte Liste: Personen, Alter
personen=[["Peter", 20],["Conny", 21],["Jonah",19]]

print(personen)
print(personen[1][0]) # Conny

# Task:
# Sie erhalten eine Liste mit den Buchstaben
# Ihres Namens. Verändern Sie einige Buchstaben
# und fügen Sie den Text wieder zusammen.

name = []
name[:] = "Peter"
print(name)
# Todo: einige Buchstaben ändern und zusammenführen
name[0]="M"
print(name)
text = str().join(name)
print(text)

# Reihenfolge ist relevant
einkauf = ["Milch", "Apfel", "Apfel",
           "Käse", "Joghurt"]
einkauf.reverse()
print(einkauf)
einkauf.sort()
print(einkauf)

# ['Apfel', 'Apfel', 'Joghurt', 'Käse', 'Milch']
print(einkauf.count("Apfel")) # 2
print(einkauf.index("Käse"))  # 3
einkauf.append("Schokolade")
einkauf.pop(3) # lösche Käse
einkauf.remove("Joghurt")
print(einkauf)
einkauf.clear() # oder einkauf=[]

# Stacks / Stapel
# last-in first-out (lifo)

stack = [1,2,3]
# füge 2 neue Element hinzu
stack.append(4)
stack.append(5)
# lösche 2 Elemente
stack.pop()  # <- lösche letztes Element
stack.pop()
print(stack)

# Task:
# Erstellen Sie eine Queue (Warteschlange, fifo)
# fügen Sie zwei Elemente hinzu
# löschen Sie zwei Elemente
queue = ["A", "B", "C"]
print(queue)
queue.append("D")
queue.append("E")
print(queue)
queue.pop(0) # lösche erstes Element A
queue.pop(0) # lösche erstes Element B
print(queue)

# Wörterbücher: Paare aus Schlüssel:Wert
# {key1:value1,key2:value2,key3:value3}

plz = {10115:"Berlin", 80331:"München",
       70173:"Stuttgart", 70180:"Stuttgart"}

# Elemente hinzufügen oder löschen
plz[10115]="Berlin Mitte"
plz[20095]="Hamburg" # neues Element
del plz[80331] # lösche München
print(plz)

print(10116 in plz) # key in plz
print(list(plz.keys()))
print(list(plz.values()))

code = 70173
print("Die Postleitzahl",code,"hat",plz[code])

# Task:
# Erstellen Sie ein Dictionary mit Name und Alter
# Ihrer Freunde und geben Sie die Namen aus
# (Angenommen Namen sind eindeutig)

friends = {"Andreas":20, "Mike":21,"Jenny":20}
name = "Andreas"
print(name, "ist", friends[name], "Jahre alt")

# Mengen (Set):
# {element1, element2,element3,...}
korb = {"Milch","Apfel","Apfel","Apfel","Apfel"}
print(korb) # {'Milch', 'Apfel'}

print("Apfel" in korb) # True
print("Banane" in korb) # False

# Mengen Operationen mit -, |, &

einkaufsliste={"Apfel", "Käse", "Joghurt"}
print("ohne:", einkaufsliste - korb)
print("oder:", einkaufsliste | korb) # alle Elemente
print("und:", einkaufsliste & korb) # Elemente in Set1 UND Set2

# Task:
# Geben Sie die Anzahl eindeutiger Buchstaben
# Ihres Namens aus.
# Geben Sie nur die Konsonanten (ohne Vokale aeiou)
# ihres Namens aus.
# Tipp: set("aaaabc")={"a","b","c"}

name = "Peter"
# -> 4 eindeutige Buchstaben
# Ptr sind Konsonanten
eindeutig = set(name)
print(name,"hat",len(eindeutig),"eindeutige Buchstaben")

vokale = set("aeiou")
print(vokale)
print(set(name)-vokale)


# löschen del für delete
meine_liste = ["a","b","c","d","e"]
del meine_liste[1:3] # lösche [b,c]
del meine_liste[-1] # lösche e
print(meine_liste)
del meine_liste
# FEHLERMELDUNG Liste existiert nicht mehr
print(meine_liste)

plz = {10115:"Berlin", 80331:"München"}
del plz[10115]
print(plz) # nur noch München

# Kopien
meine_liste = [0,1,2]
tmp = meine_liste       # keine echte Kopie!
tmp[0]=1000             # verändert Originalliste
print(meine_liste)

# echte Kopie:
meine_liste = [0,1,2]
tmp = meine_liste[:]    # meine_liste.copy()
tmp[0]=1000
print(meine_liste)      # Original bleibt erhalten


# Eingaben / Inputs

a = input("Eingabe:")
print("Eingegeben wurde:", a)

# Task:
# Erstellen Sie ein Altersrechner basierend
# auf Geburtsjahr.
jahr = input("In welchem Jahr sind Sie geboren?")
alter = 2026 - int(jahr)
print("Sie sind etwa", alter, "Jahre alt.")


# Projekt Telefonbuch
# Erstellen Sie ein Telefonbuch (als dictionary)
# mit Name und Telefonnummer
# (Name ist Key)
# Fragen Sie über 2 Inputs einen zusätzlichen
# Name und Telefonnumer ab; und fügen Sie diesen
# zum Telefonbuch hinzu.

telefonbuch = {"Trick": "+49 123",
               "Track": "(0)135",
               "Tick":  "03245"}

name= input("Bitte Name eingeben:")
phone= input("Bitte Telefonnr. eingeben:")

telefonbuch[name]=phone
print(telefonbuch)

# KONTROLLSTRUKTUREN

# Vergleiche
a = 5   # Zuweisung: a erhält den Wert 5
a == 5  # Frage: ist a gleich 5?
a <= 5  # kleiner gleich
a != 5  # ungleich

# Vergleich Strings
print("A" < "Z") # A kommt vor Z im Alphabet

# Vergleich Listen
print([1,2,3] < [1,2,4])    # True
print([1,2,3] < [1,1,9])    # False

# sequentielle Vergleich
# a < b < c -> d.h. a<b UND b<c
print(1<2<3) # True -> 1<2 und 2<3

# not, and, or
print(True and False) # False
print(True or False)  # True
print(not False)      # True

print(False or True and not False) # True
# -> False or (True and (not False))

# If Statement
# if Bedingung1:
#    Aktion 1
# elif Bedingung2:
#    Aktion 2
# elif Bedingung3:
#    Aktion 3
# else:
#    Aktion 4

a = int(input("Zahl eingeben:"))
if a<0:
    a=0
    print("Negative Zahl auf 0 gesetzt")
elif a==0:
    print("Zahl ist 0")
else:
    print("Zahl ist positiv")


# Task:
# Lassen Sie sich das Alter eingeben.
# Und geben Sie aus ob die Person
# minderjährig (<18), erwachsen (<=67),
# Rentner (>67) ist
