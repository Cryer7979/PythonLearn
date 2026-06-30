# -*- coding: utf-8 -*-
"""
Created on Tue May 12 09:50:04 2026

@author: Peter
"""

# VORLESUNG 6

# Task:
# Lassen Sie sich Zähler und Nenner eingeben.
# Und geben Sie den Quotienten aus (Zähler/Nenner)
# Fangen Sie alle möglichen Fehler ab.

try:
    zaehler = float(input("Zähler:"))
    nenner = float(input("Nenner:"))
    print("Quotient=", zaehler/nenner)
except ValueError:
    print("keine Zahl eingegeben")
except ZeroDivisionError:
    print("Nenner darf nicht 0 sein")
except:
    print("Sonstiger Fehler")


# Abfangen von Funktionen

def fehler_funk():
    return 1+"eins" # <- TypeError

try:
    fehler_funk()
except TypeError as err:
    print("Fehler", err)


# Namensräume

def funk1():
    name = "Conny"
    print("innerhalb Funk1:", name)

def funk2():
    global name
    name="Jonah"
    print("innerhalb Funk2:", name)

name = "Peter"
funk1()
print("Außerhalb von Funktion:", name)
funk2()
print("Außerhalb von Funktion:", name)


# KLASSEN
# class KLASSENNAME:

class Person:
    """Meine erste Klasse"""  # Beschreibung
    def wer(self):
        return "Ich bin's"

p = Person()  # Objekt p wird erstellt
print(p.wer()) # Methode wer() wird aufgerufen

c = Person() # zweites Objekt erzeugt
print(c.wer())

# bei Initialisierung (Objekt wird erstellt)
# möchte ich Werte übergeben

class Person:
    def __init__(self, name): # _ _ init _ _
        self.n = name
    def wer(self):
        print("Ich bin", self.n)

p = Person("Peter") # Person.__init__(self=p,name="Peter")
c = Person("Conny")
p.wer()  # Person.wer(p)
c.wer()

# Attribute direkt aufrufen
print(p.n, "und", c.n)


# Task:
# Definieren Sie die Klasse Komplex
# mit zwei Zahlen (Realteil+ Imaginärteil)
# Eine Komplexe Zahl soll entsprechend
# definiert und ausgegeben werden können.

class Komplex:
    def __init__(self,r,i):
        self.re = r
        self.imag = i

    def wert(self):
        print(self.re,"+",self.imag,"*i")

x = Komplex(3,4) # Komplex.__init__(x,3,4)
x.wert() # soll 3+4*i ausgeben.
# Aufruf Komplex.wert(x)

# Klassenattribute

class StudentIn:
    semester = 1 # Klassenattribut
    def __init__(self, name):
        self.name = name

p = StudentIn("Peter")
c = StudentIn("Conny")

print("Semester", p.semester,"und",c.semester)


# Beispiel Fachliste
class StudentIn:
    faecher = []
    def __init__(self,name):
        self.name = name
    def add_fach(self, fach):
        self.faecher.append(fach)

p = StudentIn("Peter")
c = StudentIn("Conny")
p.add_fach("Mathe")
p.add_fach("Prog")
c.add_fach("BWL")
print(p.name,"Fächer",p.faecher)
print(c.name,"Fächer",c.faecher)

# Task:
# korrigieren Sie das Beispiel
class StudentIn:
    def __init__(self,name):
        self.name = name
        self.faecher = [] # <- kein Klassenattribut

    def add_fach(self, fach):
        self.faecher.append(fach)

p = StudentIn("Peter")
c = StudentIn("Conny")
p.add_fach("Mathe")
p.add_fach("Prog")
c.add_fach("BWL")
print(p.name,"Fächer",p.faecher)
print(c.name,"Fächer",c.faecher)


# BEISPIEL FAHRZEUG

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

    def beschreibung(self):
        print(self.hersteller,"von", self.jahr)

m = Fahrzeug("Mercedes",2026) # Fahrzeug(m,"Merc",2026)
m.beschreibung()

m.kmstand() # 0km
m.erhoehe_kmstand(10)
m.erhoehe_kmstand(5)
m.erhoehe_kmstand(-3) # wird abgefangen
m.__km = 8  # private Variable können nicht gesetzt werden
m.kmstand() # 15km


# privaten Attribut:
# definieren Sie die Klause Haus uns setzen Sie
# den Maximalpreis
# testen Sie zuerst mit normalem dann privatem
# Attribut.

class Haus:
    def __init__(self):
        self.__maxPreis = 0

    def verkauf(self):
        print("Preis:", self.__maxPreis)

    def setzeMaxPreis(self, p):
        self.__maxPreis = p

h = Haus()
h.setzeMaxPreis(100)
h.__maxPreis = 80   # funktioniert nicht mehr
h.verkauf() # gibt den Maxpreis an

# Task Konto:
# Erstellen Sie eine Klasse Konto
# mit den Methoden: getKontostand, transaktion(x)
# transaktionen nur Zulassen sofern Konto noch
# gedeckt ist (positiv ist danach)

class Konto:
    def __init__(self,name):
        self.n = name
        self.__kontostand = 0
    def transaktion(self, betrag):
        if self.__kontostand+betrag >0:
            self.__kontostand = self.__kontostand+betrag
        else:
            print("nicht genug Guthaben")
    def getKontostand(self):
        print(self.__kontostand)

k = Konto("Peter")
k.transaktion(100)
k.transaktion(-100000)
k.getKontostand()
