# -*- coding: utf-8 -*-
"""
Created on Tue Jun 16 09:50:13 2026

@author: Peter
"""

# MATPLOTLIB

# Farbe und Stricharten

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,10,500)
plt.plot(x,np.sin(x), linestyle="dashed",
             linewidth=2.5, color="skyblue")
plt.plot(x,np.cos(x), linestyle="-",
             linewidth=0.75, color="coral")
plt.plot(x,np.sin(2*x), linestyle=":",
             linewidth=2.00, color=(0.3,0.9,0.4,0.9))
plt.plot(x,np.cos(2*x), linestyle="-.",
             linewidth=1.00, color="#ff11bb")

plt.show()

# Task:
# Erstellen Sie einen Plot von cos(1/x)
# a.) warum sieht der so aus?
# b.) was passiert mit mehr / weniger Stützstellen
# c.) testen Sie unterschiedliche Farben / Linienarten
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,0.1,500)
plt.plot(x,np.cos(1/x))
plt.show()

# Histogramm
alter = np.random.randn(100)+20
plt.hist(alter, bins=6)
plt.show()

# Boxplot
plt.boxplot(alter)
plt.show()


# Mehrere Variablen
# Bsp. Untersuchung Alter und Note

alter = np.random.randn(100)+20
note = np.random.randn(100)/3+2
plt.scatter(alter,note)
plt.xlabel("Alter")
plt.ylabel("Note")
plt.show()


# Task:
# Erstellen Sie zwei mal 100 normalverteilte
# Zufallszahlen (x,y). Erstellen Sie den plot
# für x und z gegeben:
# 1.) z = y
# 2.) z = y+x
# 3.) z = y-x
# Was finden Sie?

x = np.random.randn(100)
y = np.random.rand(100)

# 1.
z = y
plt.scatter(x,z)
#plt.show()

# 2.
z = y+x
plt.scatter(x,z)
#plt.show()

# 3.
z = y-x
plt.scatter(x,z)
plt.show()


# 2D Histogram:
n = 1000000
alter = np.random.randn(n)+20
note = np.random.randn(n)/3+2
plt.scatter(alter,note)
plt.xlabel("Alter")
plt.ylabel("Note")
plt.show()

plt.hist2d(alter,note)
plt.show()


# 3D Plotting

X = np.arange(-5,5,0.25)
Y = np.arange(-5,5,0.25)
X,Y = np.meshgrid(X,Y)
Z=Y**2+X**2
fig = plt.figure()
ax = fig.add_subplot(111,projection="3d")
surf=ax.plot_surface(X,Y,Z)
plt.show()

# Plot mit 4 Variablen

x = np.random.rand(10)
y = np.random.rand(10)
z = np.cos(x)
w = np.square(y*10)

plt.scatter(x,y,c=z,s=w) # color, size
plt.xlabel("x")
plt.ylabel("y")
plt.show()


# Task:
# Erstellen Sie ein Scatterplot mit zufälligen Zahlen
# Die Farbe und Größe soll durch
# z = 50*(x^2+y^2) gegeben sein
n = 100
x = np.random.randn(n)
y = np.random.randn(n)
z = 50*(x**2+y**2)
plt.scatter(x,y,c=z,s=z)
plt.show()

# GUI Grafical User Interfaces
# tkinter
# +: cross-platform, Python standard libary,einfach
# -: weniger modern


import tkinter as tk

w = tk.Tk()
w.title("Mein erstes Fenster")
w.mainloop()


w = tk.Tk()
w.title("mein Fenster")
hello = tk.Label(text = "Hallo zusammen")
hello.pack()  # hinzufügen zum Fenster
w.mainloop()


# Widget:
# Label(): Text anzeigen
# Button(): Button zum anklicken
# Entry(): einzeiliges Eingabefeld
# Text(): mehrzeiliges Eingabefeld
# CheckButton(): binary Auswahlmöglichkeit
# RadioButton(): Auswahl exklusiver Möglichkeiten
# Combobox(): Dropdown Menü
# Frame(): Rechteckige Region um Widgets zu gruppieren

# Farbe
w = tk.Tk()
myLabel = tk.Label(
    text = "Hallo",
    foreground="lightgray",
    background="darkblue",
    width=10,
    height=10
    )
myLabel.pack()
w.mainloop()

# Button
w = tk.Tk()
myButton = tk.Button(
    text = "Hallo",
    foreground="lightgray",
    background="darkblue",
    width=10,
    height=10
    )
myButton.pack()
w.mainloop()


# Frames

frm1 = tk.Frame()
lbl1 = tk.Label(master=frm1,text="Frame 1")
lbl1.pack()

frm2 = tk.Frame()
lbl2 = tk.Label(master=frm2,text="Frame 2")
lbl2.pack()

frm2.pack()
frm1.pack()

w.mainloop()

# Geometry Manager
# .pack()

# Vergrößern bzw. verkleinern des Fensters
w = tk.Tk()
frm1 = tk.Frame(width=200,height=100,bg="red")
frm1.pack(fill=tk.Y,side=tk.LEFT)

frm2 = tk.Frame(width=100,bg="yellow")
frm2.pack(fill=tk.BOTH,side=tk.LEFT, expand=True)

frm3 = tk.Frame(width=50,bg="blue")
frm3.pack(side=tk.LEFT)

w.mainloop()

# .place um Pixelgenau zu platzieren

w = tk.Tk()
frm = tk.Frame(width=200,height=150)
frm.pack()

lbl1 = tk.Label(text="Label bei 0,0", bg="blue")
lbl1.place(x=0,y=0)

lbl2 = tk.Label(text="Label bei (100,75)",bg="red")
lbl2.place(x=100,y=75)

w.mainloop()


# .grid() um in Tabelle zu positionieren
w = tk.Tk()

for i in range(3):
    for j in range(3):
        frm = tk.Frame(relief=tk.RAISED,
                       borderwidth=1)
        frm.grid(row=i,column=j,padx=5,pady=5)
        lbl = tk.Label(master=frm,
            text=f"Zeile {i}\nSpalte {j}")
        lbl.pack()

w.mainloop()

# Task:
# Erstellen Sie ein 2x2 Fenster mit 4
# unterschiedlichen Elementen

w = tk.Tk()
lbl = tk.Label(text="Label")
btn = tk.Button(text="Button")
entr = tk.Entry()
frm = tk.Frame(bg="red", width=10, height=10)
lbl.grid(row=0,column=0)
btn.grid(row=1,column=0)
entr.grid(row=0,column=1)
frm.grid(row=1,column=1)
w.mainloop()

# Telefonbuch
w = tk.Tk()
lblName = tk.Label(text="Name")
entrName = tk.Entry()
lblPhone = tk.Label(text="Phone")
entrPhone = tk.Entry()
btnSave = tk.Button(text="Speichern")
btnDel = tk.Button(text="Löschen")

lblName.grid(row=0,column=0)
entrName.grid(row=0,column=1)

lblPhone.grid(row=1,column=0)
entrPhone.grid(row=1,column=1)

btnSave.grid(row=2,column=0)
btnDel.grid(row=2,column=1)
w.mainloop()


# command bei Buttons

# Funktion zum Ausführen bei Buttonklick
def increase():
    value = int(lbl["text"])
    lbl["text"]=str(value+1)

def decrease():
    value = int(lbl["text"])
    lbl["text"]=str(value-1)

w = tk.Tk()
lbl = tk.Label(text="0")

btn_decrease = tk.Button(text="-",
                         command=decrease)
btn_increase = tk.Button(text="+",
                         command=increase)
btn_decrease.grid(row=0,column=0)
lbl.grid(row=0,column=1)
btn_increase.grid(row=0,column=2)
w.mainloop()


# Task:
# Fügen Sie einen "-" (Minus) Button ein,
# um den Wert zu senken.
