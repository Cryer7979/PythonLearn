# -*- coding: utf-8 -*-
"""
Created on Tue May 19 09:54:53 2026

@author: Peter
"""
# VORLESUNG 7

class Fahrzeug():
    """Klasse um Fahrzeug darzustellen"""
    def __init__(self, hersteller, jahr):
        self.hersteller = hersteller
        self.jahr = jahr
        self.__km = 0   # _ _ varname = private variable

    def kmstand(self):
        print(self.__km,"km")

    def erhoehe_kmstand(self,kilometer):
        if kilometer >= 0:
            self.__km = self.__km+kilometer
        else:
            print("nicht zurückdrehen")

    def hupen(self):
        print("tüüüüt")

    def beschreibung(self):
        print(self.hersteller,"von", self.jahr)

m = Fahrzeug("Mercedes",2026) # Fahrzeug(m,"Merc",2026)
m.beschreibung()

# VERERBUNG

class Fahrrad(Fahrzeug): # Fahrrad erbt von Fahrzeug
    def __init__(self, hersteller, jahr):
        super().__init__(hersteller, jahr)
        # oder
        # Fahrzeug.__init__(self, hersteller, jahr)

    def hupen(self): # überschreibe Methode "hupen"
        print("Fahrrad hat keine Hupe")

    def klingel(self):
        print("klingeling")

f = Fahrrad("BMX", 2026)
f.beschreibung()
f.hupen()
f.klingel()


# Task:
# Erstellen Sie eine Klasse "Person" mit den
# Attributen name und alter, sowie der Methode
# "vorstellen()" (soll etwas sinnvolles ausgeben).
# Erstelle eine abgeleitet Klasse "Arbeitnehmer"
# mit dem zusätzlichen Attribut "jobtitel"
# und überschreibe die Methode "vorstellen()"

class Person():
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter
    def vorstellen(self):
        print("Hey, ich bin", self.name,
              "und ich bin",self.alter,"Jahre alt.")

p = Person("Tina", 20)
p.vorstellen()

class Arbeitnehmer(Person):
    def __init__(self, name, alter, jobtitel):
        super().__init__(name, alter)
        self.jobtitel = jobtitel

    def vorstellen(self):
        print("Guten Tag. Mein Name ist",
              self.name,". Ich bin hier tätig als",
              self.jobtitel)

a = Arbeitnehmer("Andrea Arbeit",50, "CEO")
a.vorstellen()

# Vererbung in der Regel dann mit mehr
# Funktionalität. Geht aber auch mit weniger.

class Rechteck:
    def __init__(self, laenge, breite):
        self.laenge = laenge
        self.breite = breite
    def inhalt(self):
        return self.laenge * self.breite

r = Rechteck(3,5)
print(r.inhalt())

class Quadrat(Rechteck):
    def __init__(self, laenge):
        super().__init__(laenge, laenge)

q = Quadrat(4)
print(q.inhalt())

# Mehrfachvererbung
# class KINDERKLASSE(ELTERN1, ELTERN2):

class Mama():
    def __init__(self,name):
        self.name = name
    def vorstellen(self):
        print("Ich bin die Mama")
    def backen(self):
        print("Ich kann backen")

class Papa():
    def __init__(self,name):
        self.name = name
    def vorstellen(self):
        print("Ich bin der Papa")
    def kochen(self):
        print("Ich kann kochen")

m = Mama("Maria")
p = Papa("Max")
m.vorstellen()
p.vorstellen()

class Ich(Mama, Papa): # Mehrfachvererbung
    def __init__(self,name):
        super().__init__(name)
        #Papa.__init__(self,name)

i = Ich("Mini")
i.backen()  # Methode von Mama
i.kochen()  # Methode von Papa
i.vorstellen()  # Achtung: "Ich bin die Mama"

# Polymorphismus
# unterschiedliche Klassen verwenden gleiche Methode

class Adler:
    def fliegen(self):
        print("Adler kann fliegen")

class Pinguin:
    def fliegen(self):
        print("Pinguin kann nicht fliegen")

# gemeinsame Schnittstelle:
def starteFlug(vogel):
    vogel.fliegen() # Methode fliegen aufgerufen
                    # unklar welche Klasse

a = Adler()
p = Pinguin()

starteFlug(a)
starteFlug(p)

# Task:
# Definieren Sie eine Klasse "Strasse" mit
# dem Namen und Länge
# Definieren Sie eine Methode
# get_laenge() und get_name()
# welche jeweils die Länge und den Namen ausgibt.

class Strasse:
    def __init__(self,name, laenge):
        self.name = name
        self.laenge = laenge

    def get_laenge(self):
        print(self.laenge)

    def get_name(self):
        print(self.name)

s1 = Strasse("B1",5)
s2 = Strasse("A2",10)

s1+s2 # funktioniert noch nicht
print(s1) #<__main__.Strasse object at 0x01F5GH435>


# Operationen
# +:    obj.__add__(self,other)
# -:    obj.__sub__(self,other)
# *:    obj.__mul__(self,other)
# /:    obj.__truediv__(self,other)
# //:   obj.__floordiv__(self,other)
# %:    obj.__mod__(self,other)
# **:   obj.__pow__(self,other)
# str:  obj.__str__(self) bsp. für print(obj)



class Strasse:
    def __init__(self,name, laenge):
        self.name = name
        self.laenge = laenge
    def __str__(self):
        return self.name+" mit Länge "+str(self.laenge)
    def __add__(self,other):
        return Strasse("neue Strasse",
                       self.laenge+other.laenge)

s1 = Strasse("B1",5)
s2 = Strasse("A2",10)

print(s1) # print(Strasse.__str__(s1))
s3 = s1+s2
print(s3)


# Task:
# Erstellen Sie eine Klasse Vektor mit einem
# 2-dimensionalen Vektor mit einem x und y Wert.
# 2 Objekte von der Klasse Vektor sollen addiert
# und subtrahiert werden können.

class Vektor:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self,other):
        return Vektor(self.x+other.x,
                      self.y+other.y)
    def __str__(self):
        return str(self.x)+","+str(self.y)

a = Vektor(3,2)
b = Vektor(1,-1)
c = a+b   # Vektor.__add__(self=a,other=b)
# x-Koordinaten addieren, y-Koordinaten addieren
print(c)  # Sollte (4,1) ausgeben (3+1,2+(-1))


# DATEN LESEN UND SCHREIBEN

import os # operating system
print(os.getcwd()) # current working directory

# open(DATEINAME,ART)
# Art = "w" (write), "a" (append), "r" (read)
#       "r+" (read & write)

# Datei schreiben
with open("meine_datei.txt", "w") as f:
    f.write("erste Zeile\nZweite Zeile")

with open("meine_datei.txt", "a") as f:
    f.write("\nDritte Zeile")

# Datei lesen
with open("meine_datei.txt", "r") as f:
    daten = f.read()
print(daten)

# check ob Datei vorhanden ist
if os.path.isfile("meine_datei.txt"):
    print("Datei ist vorhanden")
else:
    print("Datei ist nicht vorhanden")

# JSON
# leichtes Speichern von Datenstrukturen
# json.dump(.) zum speichern
# json.load(.) zum laden

import json
liste = [1,2,"text"]

with open("info.txt","w") as f:
    json.dump(liste,f)

with open("info.txt", "r") as f:
    geladene_liste = json.load(f)
print(geladene_liste)

# TELEFONBUCH PROJEKT
# 1.) Erstellen Sie eine Klasse Telefonbuch
# 2.) speichern Sie das Telefonbuch unter tel.txt

# einmalig ausführen
#with open("tel.txt","w") as f:
#    json.dump(dict(),f)


class Telefonbuch():
    def __init__(self):
        with open("tel.txt", "r") as f:
            telBuch = json.load(f)
        self.telBuch = telBuch
    def hinzufuegen(self):
        name=input("Name:")
        phone=input("Phone:")
        self.telBuch[name]=phone

    def loeschen(self):
        name=input("Name:")
        del self.telBuch[name]

    def anzeigen(self):
        print(self.telBuch)

    def suchen(self):
        name=input("Name:")
        print(name,"mit Nr.",self.telBuch[name])

    def speichern(self):
        with open("tel.txt","w") as f:
            json.dump(self.telBuch,f)

t = Telefonbuch()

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
        t.hinzufuegen()
    elif x == "2":
        t.loeschen()
    elif x == "3":
        t.suchen()
    elif x == "4":
        t.anzeigen()
    elif x == "0":
        t.speichern()
        break
    else:
        print("keine gültig Auswahl")
