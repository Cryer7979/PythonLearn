# -*- coding: utf-8 -*-
"""
Created on Tue Jun  9 09:45:58 2026

@author: Peter
"""

# VORLESUNG 8

# Daten laden und speichern

import pandas as pd

df = pd.DataFrame([["Michael","Jackson",1958,-400],
                   ["Britney", "Spears",1981,70],
                   ["Adele","",1988,220]],
    columns=["Vorname","Name","Jahr","Vermögen"])


import os
# passe Arbeitsverzeichnis an
os.chdir(r"C:\Users\Peter\Desktop\Hochschule\vorlesungen\programming\lecture_notes")

df.to_csv("daten.csv", index=False)

daten = pd.read_csv("daten.csv")
print(daten)

# Daten bearbeiten
print(df["Vermögen"])

# neue Spalte
df["weiblich"]=[0 if x=="Michael"
                else 1 for x in df["Vorname"]]

# filtern
print(df[df["Jahr"]<1980])

df["Vermögen"].sum()

# gruppieren
grp = df.groupby("weiblich")
print(grp.get_group(1))
grp.sum() # summieren



from sklearn.datasets import load_wine
import pandas as pd
import numpy as np
wine = load_wine()

df = pd.DataFrame(data=np.c_[wine["data"],
                wine["target"]],
                 columns = wine["feature_names"]+
                 ["target"])
df.head()

desc = df.describe()
print(desc)

df["target"].value_counts()


# Task:
# Fragen:
# a.) Wie viele Weine haben ein Magnesiumgehalt>150
# b.) Durchschnittliche Alkoholgehalt pro Target-Klasse
# c.) Speichern Sie die Weine mit target=1
#     in einer Datei wein.csv

# a.)
len(df[df["magnesium"]>150])
# b.)
grp = df.groupby("target")
grp["alcohol"].mean()

# c.)
df[df["target"]==1].to_csv("wein.csv")


# GRAFIKEN mit MATPLOTLIB

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0,6,13) # zerlege 0-6 in 13 Punkte
print(x)

# Punkte
plt.scatter(x,np.sin(x))
plt.show()

# Linie
plt.plot(x,np.sin(x))
plt.show()

# Vergleich
x5 = np.linspace(0,6,5)
x500 = np.linspace(0,6,500)
plt.plot(x5,np.sin(x5), label="5 Werte")
plt.plot(x500,np.sin(x500), label="500 Werte")
plt.legend()
plt.show()


# mit Achsen und Titel
x = np.linspace(0,2,100)
plt.plot(x,x,label="linear")
plt.plot(x,x**2,label="quadratisch")
plt.plot(x,x**3,label="kubisch")
plt.xlabel("X-Achse")
plt.ylabel("Y-Achse")
plt.title("Schaubild")
plt.legend()
plt.show()

# Task:
# Plotten Sie die Log-Funktion von 0.01 bis 6
# Tipp: np.log()

x = np.linspace(0.01,6)
y = np.log(x)
plt.plot(x,y)
plt.show()

# Säulendiiagramm

laender = ["USA", "China", "BRD", "Japan", "UK"]
medaillen = [56,57,38,38,37]
plt.bar(laender, medaillen)
plt.show()

laender = ["USA", "China", "BRD", "Japan", "UK"]
maenner = [30,25,20,15,17]
frauen = [26,32,18,23,20]

breite = 0.35

bar1 = plt.bar(laender, maenner, breite,
               label="Männer")
bar2 = plt.bar(laender, frauen, breite,
               bottom=maenner, label="Frauen")
plt.title("Medaillenspiegel")
plt.ylabel("Anzahl Medaillen")
plt.legend()
plt.show()

# nebeneinander
x = np.arange(len(laender))
bar1 = plt.bar(x-breite/2, maenner, breite,
               label="Männer")
bar2 = plt.bar(x+breite/2, frauen, breite,
               label="Frauen")
plt.title("Medaillenspiegel gemäß Land/Geschlecht")
plt.ylabel("Anzahl Medaillen")
plt.xticks(x,laender)
plt.legend()
plt.show()


# Kuchendiagramm
namen = ["SpaceX","Tesla","Boring","NeuralLink"]
value = [30,25,15,40]
explode=(0.1,0,0,0)
plt.pie(value, labels=namen,shadow=True,
        autopct="%1.1f%%",
        explode=explode)
plt.show()

# Punktwolke
zigaretten=[0,0,10,5,0,0,0,20,2,40]
lebensdauer=[75,82,67,72,82,81,90,72,77,69]
plt.scatter(zigaretten, lebensdauer)
plt.show()
