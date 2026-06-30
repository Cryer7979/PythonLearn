# -*- coding: utf-8 -*-
"""
Created on Tue Jun 30 09:46:41 2026

@author: Peter
"""

import socket
import threading
q = list(range(100,2000))

def portscan(port):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        conn = s.connect(("127.0.0.1", port))
        return True
    except:
        return False

def checker():
    while len(q)>0:
        x = q.pop(0)  # hole nächsten port
        if portscan(x):
            print(x, "WAR OFFEN")
        #else:
        #    print(x, "war geschlossen")

for x in range(0,30):
    t = threading.Thread(target=checker)
    t.start()


# Flask & SQLite

import sqlite3
# Verbindung zur Datenbank
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
# Tabelle erstellen
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
    )
               """)
conn.commit()
conn.close()

# DATEN EINFÜGEN
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""
INSERT INTO users (name,age)
    VALUES ('Bob',31)
               """)
conn.commit()
conn.close()

# DATEN ABFRAGEN
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""
SELECT * FROM users
               """)
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()


# Flask
# Web-Framwork für schnelle Entwicklung von
# Web Anwendungen

# für Mac
# im Terminal:
# conda activate base
# conda install flask

# für Windows:
# in Anaconda Prompt
# pip install flask

# Check wohin installiert wurde
import sys
print(sys.executable)

import flask
print(flask.__file__)
# Ende Check

# erste Flask App
from flask import Flask
app = Flask(__name__)

@app.route("/") # 127.0.0.1:5000/ -> index()
def index():
    return "Hallo Welt"

# http://127.0.0.1:5000/zwei
@app.route("/zwei")
def index2():
    return "Zweite Seite"

app.run() # auführen

# Erstellen Sie eine Flask App
# die eine HTML Seite zurückgibt

from flask import Flask
app = Flask(__name__)

@app.route("/")
@app.route("/index")
def index():
    user = {"username":"Peter"}
    return f"""
<html>
    <head>
        <title>Meine Seite</title>
    </head>
    <body>
        <h1>Hallo {user["username"]}</h1>

    </body>
</html>
"""
app.run()



# templates aufruf
# Ordner templates erstellen

from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("test.html")
app.run()


# greeting
from flask import Flask, render_template

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("greeting.html",
                           name="Peter")
app.run()


# http://127.0.0.1:5000/?name=Peter
from flask import request

app = Flask(__name__)
@app.route("/")
def index():
    # zieht name aus URL, default ist alle
    return render_template("greeting.html",
      name=request.args.get("name","alle"))
app.run()

# Formular

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/greeting", methods=["POST"])
def greetings():
    myname = request.form.get("name","alle")
    return render_template("greeting.html",
      name=myname)

app.run()

# Task:
# Erstellen Sie einen BMI Rechner
# BMI = Gewicht / Größe^2

app = Flask(__name__)
@app.route("/")
def index():
    return render_template("bmi.html")

@app.route("/bmi-result", methods=["POST"])
def bmi_result():
    groesse = float(request.form.get("groesse"))
    print("Größe:",groesse)
    gewicht = float(request.form.get("gewicht"))
    print("Gewicht:",gewicht)
    bmi = round(gewicht/groesse**2,2)
    print(bmi)

    return render_template("bmi-result.html",
      groesse=groesse, gewicht=gewicht,
      bmi=bmi)

app.run()


# Finanz-Beispiel
import yfinance as yf

stock = yf.Ticker("MSFT")
stock_price = stock.history(period="5y")

# Task:
# Erstellen Sie eine Funktion
# die für ein beliebigen Tickersymbol
# Beispiel Apple als "AAPL"
# den Aktienkurs (Closing Price)
# der letzten 5 Jahre zurückgibt
import pandas as pd
import matplotlib.pyplot as plt
def get_stock_price(ticker):
    try:
        stock = yf.Ticker("MSFT")
        stock_price = stock.history(period="5y")
        return stock_price["Close"]
    except:
        print("Fehler beim Zugriff")
        return None

df = get_stock_price("AAPL")

# Zeigen Sie diesen Grafisch
plt.plot(df)
plt.show()
