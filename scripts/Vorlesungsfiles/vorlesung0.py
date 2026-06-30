# support: tobias.wolf@hs-furtwangen.de

# Kommentare

print("Hallo")

a = 2
b = 3.141
c = True
d = "Ein Text"
print(a,b,c,d)


# Berechnungen

e = a+b
print(e)

# Operator  Bedeutung   Beispiel
# +         Addition    2+3=5
# -         Subtraktion 2-3=-1
# *         Multipli.   2*3 = 6
# /         Division    19/5=3.8
# //        Floor Divi  19//5=3
# %         modulo(rest)19%5=4
# **        Potenz      2**3=8
# round()   runden      round(2.3)=2

# Task 1:
# Setzen Sie eine Variable x = Zahl.
# Geben Sie aus ob die Variable gerade (Ausgabe 0)
# oder ungerade (Ausgabe 1) ist.

x = 13
print(x % 2)

# Task 2:
# Berechnung vom BMI
# Gegeben dem Gewicht (in kg) und Größe (in m)
# Berechnen Sie den BMI = Gewicht / Größe^2

gewicht = 70
groesse = 1.75
bmi = gewicht / groesse**2
print("Ihr BMI ist",round(bmi,2))

# String Operationen
print(3*"Py")


# Addiere String
print("Hal" + "lo") # Hallo

# P  y  t  h  o  n
# 0  1  2  3  4  5
#-6 -5 -4 -3 -2 -1

txt = "Python"
print(txt[1:4]) # yth
print(txt[:-2])

# Task:
# Selektieren Sie Ihren Vorname aus
# ihrem vollen Namen

name = "Peter Schanbacher"
print(name[0:5])

# String Operations
print("python".capitalize())        # Python
print("PythonPython".count("thon")) # 2
print("python".find("y"))           # 1
print("thon" in "python")           # True
print("python".isnumeric())         # False (keine Zahl)
print("123".isnumeric())            # True
print("python".replace("p","j"))    # jython
print(str().join(["p", "yth", "on"])) # python
print("python ist gut".split(" ")) # Wörter in Liste
print("python".upper())             # PYTHON
print(len("python"))                # 6

# Task
# Lösen Sie den voherigen Task für beliebige Namen
name = "Maximilian Muster"
p = name.find(" ")
print(name[0:p])

# Achtung
a = 5
print(3*a)
a = "5"
print(3*a)

print(str(5)*3) # Zahl zu String
print(float("5") * 3) # String zu Zahl

float("hallo") # FEHLERMELDUNG


# FUNKTIONEN
# def FUNKTIONSNAME

def hallo():
    print("Guten Tag")    # <- in Funktion
print("Auf Wiedersehen")  # <- nicht in Funktion

hallo() # Aufruf Funktion


def meine_summe(x,y):
    print(x,"+",y,"=",x+y)

meine_summe(3,5)


def meine_summe2(x,y):
    return x+y

s= meine_summe2(3,5)
print(s)

# Task:
# Erstellen Sie eine Funktion welche den Vornamen
# und Nachnamen als Argument erhält
# und den vollständigen Namen zurückgibt

def name(vor, nach):
    return vor+" "+nach

voll = name("Peter", "Schanbacher")
print(voll)

# Task:
# erstellen Sie eine Funktion istGerade(x)
# welche zurückgibt ob x gerade ist (Ausgabe True)
# oder ungerade ist (Ausgabe False)

def istGerade(x):
    rest = x%2
    return rest==0  # Frage: ist rest gleich 0?

print(istGerade(4))
