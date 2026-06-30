# -*- coding: utf-8 -*-
"""
Created on Tue Jun 23 09:53:37 2026

@author: Peter
"""


import tkinter as tk
def increase():
    value = int(lbl["text"])
    lbl["text"]=str(value+1)

w = tk.Tk()
lbl = tk.Label(text="0")
btn_increase = tk.Button(text="+",
                         command=increase)
lbl.grid(row=0,column=1)
btn_increase.grid(row=0,column=2)
w.mainloop()

# Task:
# Erstellen Sie ein Fenster mit einem Button
# immer wenn man auf den Button klickt soll
# darauf "Kopf" oder "Zahl" erscheinen

import random
def spiel():
    if random.random()<0.5:
        btn["text"]="Kopf"
    else:
        btn["text"]="Zahl"

w = tk.Tk()
btn = tk.Button(text="Klick",
                         command=spiel)
btn.pack()
w.mainloop()


import random
def spiel():
    if random.randint(0,1)==0:
        ausgabe["text"]="Kopf"
    else:
        ausgabe["text"]="Zahl"

fenster = tk.Tk()
ausgabe = tk.Label(text="-")
knopf = tk.Button(text="Klick",
                         command=spiel)
ausgabe.pack()
knopf.pack()
fenster.mainloop()



# Radio-Buttons
import tkinter as tk
def sel():
    selection = "Wahl: " + str(var.get())
    lbl["text"]=selection

w = tk.Tk()
var = tk.IntVar(value=1) # defaultwert = 1
r1 = tk.Radiobutton(text="Option 1", variable=var,
                    value = 1, command=sel)
r1.pack()
r2 = tk.Radiobutton(text="Option 2", variable=var,
                    value = 2, command=sel)
r2.pack()
r3 = tk.Radiobutton(text="Option 3", variable=var,
                    value = 3, command=sel)
r3.pack()
lbl = tk.Label()
lbl.pack()
w.mainloop()


# Task:
# Erstellen Sie ein °Fahrenheit zu °Celsius
# Umrechner. Mit Radiobuttons können Sie einstellen
# ob man von °F -> °C oder °C -> °F berechnet.
# Ein Eingabefeld für die Gradzahl
# und ein Ausgabefeld für die berechnete Gradzahl
# und Berechnenbutton
# °C=5/9*(°F-32)

import tkinter as tk
def choice():
    if var.get()==1:
        lbl["text"]="°F"
        lblgrad["text"]="°C"
    else:
        lbl["text"]="°C"
        lblgrad["text"]="°F"

def calc():
    value = float(ent.get())
    if var.get()==1:
        degree = 9/5*value+32
        degree = round(degree,2)
        lbl["text"]=str(degree)+"°F"
        lblgrad["text"]="°C"
    else:
        degree = 5/9*(value-32)
        degree = round(degree,2)
        lbl["text"]=str(degree)+"°C"
        lblgrad["text"]="°F"


w = tk.Tk()
var = tk.IntVar(value=1) # defaultwert = 1
r1 = tk.Radiobutton(text="°C->°F", variable=var,
                    value = 1, command=choice)
r1.grid(column=0, row=0)
r2 = tk.Radiobutton(text="°F->°C", variable=var,
                    value = 2, command=choice)
r2.grid(column=1,row=0)
ent = tk.Entry()
ent.grid(column=0,row=1)
lblgrad = tk.Label()
lblgrad.grid(column=1,row=1)
lbl = tk.Label()
lbl.grid(column=0,row=2)
btn = tk.Button(text="Berechnen", command=calc)
btn.grid(column=0,row=3)
w.mainloop()

# MessageBox
import tkinter as tk
w = tk.Tk()
def clicked():
    #tk.messagebox.showinfo("Titel", "Inhalt")
    #tk.messagebox.showwarning("Titel", "Inhalt")
    tk.messagebox.showerror("Titel", "Inhalt")

btn = tk.Button(text="Klick", command=clicked)
btn.pack()
w.mainloop()

import tkinter as tk
w = tk.Tk()
def clicked():
    res=tk.messagebox.askyesnocancel("?","Frage")
    print(res)
    if res==True:
        print("Ja")
    elif res == False:
        print("Nein")
    else:
        print("Abbruch")

btn = tk.Button(text="Klick", command=clicked)
btn.pack()
w.mainloop()

# Spinbox / Progressbar

from tkinter.ttk import Progressbar # ttk!

def update_bar():
    bar["value"]=int(spin.get())

w = tk.Tk()
var = tk.IntVar()
var.set(30)

spin = tk.Spinbox(from_=0, to=100, width=5,
            textvariable=var, command=update_bar)
bar = Progressbar(length=200)
bar["value"]=int(var.get())
spin.grid(column=0,row=0)
bar.grid(column=0,row=1)
w.mainloop()

# Menu

import tkinter as tk
def myMessage():
    tk.messagebox.showinfo("Neu","Datei erstellt")

w = tk.Tk()

menu = tk.Menu()

new_item = tk.Menu(tearoff=0)
new_item.add_command(label="Neu", command=myMessage)
new_item.add_separator()
new_item.add_command(label="Exit",command=w.destroy)
menu.add_cascade(label="File", menu=new_item)
w.config(menu=menu)
w.mainloop()


# Multithreading
# treads: parallel + communication
# besteht aus: start, execution, sleep

import threading
import time

def hello():
    print("Hallo zusammen")

t1 = threading.Thread(target=hello)
t1.start()


import time

def my_func1():
    for x in range(0,20):
        print("eins\n", end="")
        time.sleep(0.001)

def my_func2():
    for x in range(0,20):
        print("zwei\n", end="")
        time.sleep(0.001)

#my_func1()
#my_func2()

t1 = threading.Thread(target=my_func1)
t1.start()
t2 = threading.Thread(target=my_func2)
t2.start()


# Hauptprogramm ist auch ein Thread

def my_wait():
    print("Warte...")
    time.sleep(3)
    print("done")
t1 = threading.Thread(target=my_wait)
t1.start()
print("Hauptprogramm läuft weiter")


# Threads synchronisieren
x = 1000

def myHalf():
    global x
    while (x>1):
        x = x/2
        print(x)
        time.sleep(1)
    print("Ende")

def myDouble():
    global x
    while (x<2000):
        x = x*2
        print(x)
        time.sleep(1)
    print("Ende")

t1 = threading.Thread(target=myHalf)
t2 = threading.Thread(target=myDouble)
t1.start()
t2.start()


# mit locks
import threading
import time

x = 1000
myLock=threading.Lock()

def myHalf():
    global x, myLock
    myLock.acquire()
    while (x>1):
        x = x/2
        print(x)
        time.sleep(1)
    print("Ende")
    myLock.release()

def myDouble():
    global x, myLock
    myLock.acquire()
    while (x<2000):
        x = x*2
        print(x)
        time.sleep(1)
    print("Ende")
    myLock.release()

t1 = threading.Thread(target=myHalf)
t2 = threading.Thread(target=myDouble)
t1.start()
t2.start()


# Warten auf Threads

import time

def my_func1():
    for x in range(0,20):
        print("eins\n", end="")
        time.sleep(0.001)

t1 = threading.Thread(target=my_func1)
t1.start()
t1.join(3) # warte für maximal 3 sekunden
print("ENDE")


# Events

ev = threading.Event()

def myFunc():
    print("Warte für Event")
    ev.wait()
    print("Event vorbei")

t = threading.Thread(target=myFunc)
t.start()

x = input("Setze Event (y/n):")
if x == "y":
    ev.set()

# SOCKETS

# Server Socket Methods:
# 1. bind: adresse an socket binden
# 2. listen: warte auf Anfrage
# 3. accept: akzeptiere Verbindung

# Client Socket Methods:
# 1. connect: Verbinde zu Server
# 2. send: Sende Nachricht
# 3. recv: erhalte Nachricht
# 4. close: schließe Verbindung

# ERSTELLUNG SERVER
import socket
import threading

# AF_INET = INTERNET; SOCK_STREAM = TCP
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# bind adress 127.0.0.1=localhost
s.bind(("127.0.0.1", 7890))
s.listen()  # warten auf Nachricht

def runServer():
    while True:
        client, adress = s.accept()
        print("<Server> Verbunden mit", adress)
        msg = "Hallo Client"
        # Nachricht senden
        client.send(msg.encode("ascii"))
        # Verbindung schließen
        client.close()

t = threading.Thread(target=runServer,
                     name="Mein Server")
t.start()

# check ob Thread läuft
for thread in threading.enumerate():
    print(thread.name) # Mein Server läuft

# ERSTELLUNG CLIENT
cs = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# Verbindung adress 127.0.0.1=localhost
cs.connect(("127.0.0.1", 7890))

myMessage = cs.recv(1024) # receive max 1024 bytes
cs.close()
print("<client>",myMessage.decode("ascii"))

# Portscan

try:
    port = 123
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    conn = s.connect(("127.0.0.1", port))
    print("offen")
except:
    print("Nicht offen")

# Task:
# Erstellen Sie die Funktion portscan(port):
# Scannen Sie Ihre Ports von 100-500.
# Welche Ports sind offen

def portscan(port):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        conn = s.connect(("127.0.0.1", port))
        return True
    except:
        return False

for x in range(100,500):
    if portscan(x):
        print(x, "WAR OFFEN")
    else:
        print(x, "war geschlossen")

