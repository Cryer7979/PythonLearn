# -*- coding: utf-8 -*-
"""
Created on Tue May  5 09:52:29 2026

@author: Peter
"""

# VORLESUNG 5

import statistics
data = [2,3,4,5,90]

print(statistics.mean(data)) # Durchschnitt
print(statistics.median(data)) # Median
        # quadratische Abweichung
print(statistics.variance(data))

# decimals
print(1.0 % 0.1) # falscher Rest 0.099999999995
print(0.7*1.05)
print(round(0.7*1.05,2)) # falsches abrunden

# Lösung Decimal
from decimal import Decimal
print(Decimal("1.0") % Decimal("0.1"))

print(round(Decimal("0.7")*Decimal("1.05"),2))

# Zeiten
# %a: Abkürzung Wochentag: So, Mo, ..., Sa
# %A: Wochentag: Sonntag, Montag, ... Samstag
# %d: Tag im Monat: 01,02,...,31
# %b: Abkürzung: Jan, Feb,...,Dez
# %B: Monatsname: Januar, ...., Dezember
# %m: Monat: 01,02,...,12
# %y: Jahr Abkürzung: 01,02,...,99
# %Y: Jahr: 0001,0002,...2025,2026,...,9999
# %H: Stunde: 00,01,...,23
# %M: Minute: 00,01,..,59
# %S: Sekunde 00,01,..,59
# %f: Mikrosekunde 000000,000001,999999

from datetime import date
jetzt = date.today()
print(jetzt)
print(jetzt.strftime("%d.%m.%y"))
print(
 jetzt.strftime("%d %b %Y ist ein %A am %d Tag im %B"))

tag = date(2000,1,1) # Definition Datum
print((jetzt-tag).days) # ca. 9600 Tag in dem Jahrtausend

# Task:
# Berechnen Sie an welchem Wochentag
# Sie geboren sind und wie viele Tage Sie alt sind.

geburt = date(2007,2,15)
print((jetzt-geburt).days) # ca. 7000 Tage alt
print(
 geburt.strftime("Sie wurden am %A geboren."))

from datetime import datetime
b = datetime(2026,1,31,5,59,1,123)
print(b)
print(b.year)
print(b.month)
print(b.hour)
print(b.minute)
print(b.second)

now = datetime.now()
print("Uhrzeit:", now.strftime("%H:%M:%S"))


# Messe der Zeit mit time
import time

sec1 = time.time()
print(sec1)
time.sleep(2.5) # programm läuft
sec2 = time.time()
print(sec2)
print("Dauer:", sec2-sec1, "Sekunden")


# Task:
# Berechnen Sie alle Quadrate von 0 bis 1'000'000
# mit einer
# a.) Schleife
# b.) list comprehension
# Messen Sie jeweils die Zeit.
# finden Sie einen Unterschied?
import time

start = time.time()
sq = []
for i in range(0,10**6+1):
    sq.append(i**2)
stop = time.time()
print("Dauer:", stop-start, "sek")

start = time.time()
sq = []
sq = [i**2 for i in range(0,10**6+1)]
stop = time.time()
print("Dauer:", stop-start, "sek")

# Optimierungen
# Scipy = Scientific Python

from scipy.optimize import minimize
def f(x):
    return x**2 + 4*x + 4

# minimiere f mit Startwert 0
result = minimize(f,x0=0)
print(result.x) # Ergebnis -2

# Lösen von linearem Gleichungssystem
from scipy.linalg import solve
A = [[3,1],[1,2]]
b = [9,8]
x = solve(A,b)
print(x)

# integration
from scipy.integrate import quad
def f(x):
    return x**2

res, _ = quad(f,0,1)
print(res) # Fläche


# interpolation
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import interp1d
x= [0,1,2]
y=[0,1,4]
f = interp1d(x,y,kind="quadratic") # interpolation
print(f(1.5))

x2 = np.linspace(0,2,1000)
y2 = f(x2)
plt.plot(x2,y2)
plt.scatter(x,y)
plt.show()


# Pyautogui
# Prozesse zu Automatisieren -> Tastatur / Maus
# zu simulieren

import pyautogui
print(pyautogui.position()) # Mausposition
pyautogui.moveTo(100,200, duration=1) # Maus zu 100,200
pyautogui.moveRel(50,0,duration=0.5)
pyautogui.click(100,200)
pyautogui.rightClick()
pyautogui.doubleClick()
time.sleep(2)
pyautogui.typewrite("Hallo zusammen",
                    interval=0.1) # 0.1 sec pro Buchstabe
pyautogui.press("enter")

screenshot = pyautogui.screenshot()
screenshot.save("screen.png") # Screenshot speichern


# Beispiel Malprogramm
time.sleep(3)
pyautogui.moveTo(500,500)
pyautogui.dragRel(300,0,duration=0.5)
pyautogui.dragRel(0,300,duration=0.5)
pyautogui.dragRel(-300,0,duration=0.5)
pyautogui.dragRel(0,-300,duration=0.5)


# DEBUGGING UND FEHLER

for i in range(6):
    print((5-i)/(5-i)) # Fehler in der letzten Runde
# ZeroDivisionError


# verschiedene Fehler:
while True  # SyntaxError -> ":" fehlt
    print("Hallo")

1/0  # ZeroDivisionError

var() # NameError

2+"2" # TypeError:unsupported +: 'int' and 'str'

# Fehlermeldung abfangen:
# try: ... except FEHLERNAME:...

try:
    x = int(input("Bitte Zahl eingeben:")) # ValueError für String
except ValueError:
    print("Das war keine Zahl")

# Task:
# Passen Sie das Programm oben so an,
# dass der Benutzer so lange aufgefordert wird
# eine Zahl einzugeben bis tatsächlich eine
# Zahl eingegeben wurde.

while True:
    try:
        x = int(input("Bitte Zahl eingeben:"))
        print("Danke")
        break
    except ValueError:
        print("Das war keine Zahl")
