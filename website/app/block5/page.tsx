import PythonEditor from '../../components/PythonEditor';

export default function Block5() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>5. GUI, Web & Sockets</h1>

      <section>
        <h2>Wissen vermitteln (Tutorial)</h2>

        <h3>GUIs mit Tkinter</h3>
        <p>Mit <code>tkinter</code> baust du grafische Benutzeroberflächen (Fenster, Buttons).</p>
        <ul>
          <li><b>Fenster:</b> <code>root = tk.Tk()</code> erstellt das Hauptfenster, <code>root.mainloop()</code> startet die Anwendung (hält das Fenster offen).</li>
          <li><b>Geometry Manager:</b> Bestimmen, wo Elemente liegen. <code>.pack()</code> stapelt sie einfach untereinander. <code>.grid(row=0, column=1)</code> platziert sie exakt in einem Raster.</li>
          <li><b>Buttons:</b> Bei <code>tk.Button(..., command=meine_funktion)</code> übergibst du die Funktion OHNE Klammern. Sie wird erst beim Klick ausgeführt!</li>
        </ul>

        <h3>Webserver mit Flask</h3>
        <p>Flask ist ein Micro-Framework für Webseiten in Python.</p>
        <ul>
          <li><b>Routen:</b> Mit <code>@app.route("/pfad")</code> definierst du, was passiert, wenn jemand diese URL im Browser aufruft.</li>
          <li><b>POST-Daten:</b> Wenn ein User ein Formular abschickt, landen die Daten im <code>request.form</code> Dictionary.</li>
        </ul>

        <h3>Netzwerk Sockets</h3>
        <p>Sockets sind Endpunkte für Netzwerkverbindungen. Um z.B. zu prüfen, ob ein Port auf einem Server offen ist, versuchst du dich mit <code>socket.connect((ip, port))</code> zu verbinden. Klappt das nicht, wirft Python einen Fehler.</p>
      </section>

      <section className="my-8">
        <div className="bg-purple-50 border-l-4 border-purple-400 p-6 rounded-r-lg shadow-sm">
          <h2 className="text-purple-800 mt-0">Cheat Sheet: Tkinter & Flask</h2>
          <pre className="bg-white p-4 rounded text-sm text-gray-800 border border-purple-200">
{`# Tkinter Basics
import tkinter as tk

def knopf_klick():
    print("Klick!")

root = tk.Tk()
# Button mit Grid einfügen
btn = tk.Button(root, text="Klick mich", command=knopf_klick)
btn.grid(row=0, column=0)
# root.mainloop() # Startet das Fenster

# Flask Basics
# from flask import Flask, request
# app = Flask(__name__)
#
# @app.route('/bmi', methods=['POST'])
# def bmi_rechner():
#     gewicht = float(request.form["gewicht"])
#     return f"Dein BMI-Gewicht: {gewicht}"

# Sockets (Portscanner)
import socket
s = socket.socket()
try:
    s.connect(("127.0.0.1", 80)) # IP, Port
    print("Port 80 ist offen")
except:
    print("Port ist zu")
`}
          </pre>
        </div>
      </section>

      <section>
        <h2>Wissen abfragen (Interaktiv)</h2>
        <div className="bg-blue-100 text-blue-900 p-4 rounded mb-4 text-sm">
          <b>Hinweis zu Pyodide:</b> GUIs (Tkinter) und Webserver (Flask) können nicht direkt im Browser-Terminal gerendert/gestartet werden, da es sich um Betriebssystem-Funktionen handelt. Wir konzentrieren uns hier auf die Logik (Funktionen schreiben, Sockets simulieren).
        </div>

        <h3>Task 1: Button-Logik (Kopf oder Zahl)</h3>
        <p>Schreibe die Funktion, die von einem Button aufgerufen werden soll.</p>
        <PythonEditor initialCode={`import random

# TODO: Schreibe eine Funktion 'werfe_muenze()', die zufällig "Kopf" oder "Zahl" printet.

# Simulation des Button-Klicks in Tkinter:
# btn = tk.Button(root, command=werfe_muenze)
# Wenn geklickt wird, führt Tkinter werfe_muenze() aus. Wir rufen sie hier manuell auf:
# werfe_muenze()
`} />

        <h3 className="mt-8">Task 2: Flask-Route Logik (BMI Rechner Formular)</h3>
        <p>Simuliere das Auslesen von Formular-Daten in Flask.</p>
        <PythonEditor initialCode={`# Simulation: Das kommt über request.form in Flask rein (als Strings!)
request_form = {
    "gewicht": "80",
    "groesse": "1.80"
}

def berechne_bmi_route():
    # TODO: Hole die Werte aus request_form, caste sie zu float,
    # berechne den BMI und returne einen String (z.B. "Dein BMI ist: 24.69").
    pass

print(berechne_bmi_route())
`} />

        <h3 className="mt-8">Task 3: Simpler Portscanner</h3>
        <p>Das Modul <code>socket</code> kann in Pyodide zum Teil eingeschränkt sein, aber die Try/Except Logik funktioniert.</p>
        <PythonEditor initialCode={`import socket

ziel_ip = "127.0.0.1"
test_ports = [80, 443, 8080]

# TODO: Iteriere über test_ports.
# Erstelle pro Port einen neuen socket (s = socket.socket()).
# Setze einen Timeout (s.settimeout(0.5)).
# Versuche dich zu verbinden: s.connect((ziel_ip, port))
# Fange Fehler (Exceptions) ab.
# Printe "Port [X] offen", wenn es klappt, sonst "Port [X] zu".

`} />
      </section>
    </div>
  );
}
