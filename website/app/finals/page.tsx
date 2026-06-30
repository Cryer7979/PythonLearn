import PythonEditor from '../../components/PythonEditor';

export default function Finals() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1 className="text-red-700">Finals: Die Gesamtprüfung</h1>

      <p>
        Willkommen zur ultimativen Gesamtprüfung! Hier wird das Wissen aus allen 5 Vorlesungsblöcken kombiniert.
        In der Klausur musst du in der Lage sein, verschiedene Konzepte (Kontrollstrukturen, Datentypen, Funktionen und Module)
        miteinander zu verknüpfen.
      </p>

      <section className="my-8">
        <div className="bg-gray-100 p-6 rounded-lg border border-gray-300 shadow-sm">
          <h2 className="mt-0">Mega Cheat Sheet: Zusammenfassung aller Blöcke</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
            <div>
              <h3 className="text-blue-600 mt-2">1. & 2. Basics & Logik</h3>
              <ul className="pl-4">
                <li><code>+ - * / % **</code> (Modulo %, Potenz **)</li>
                <li><code>list.append(x)</code>, <code>list.pop(0)</code> (Queue)</li>
                <li><code>dict[key] = value</code></li>
                <li><code>set1 - set2</code> (Differenz)</li>
                <li><code>if x &gt; 5: ... elif x == 5: ... else: ...</code></li>
                <li><code>for i in range(start, ende, schritt):</code></li>
                <li><code>while True: ... if bedingung: break</code></li>
                <li><code>def funktion(param="default", *args): return x</code></li>
              </ul>
            </div>
            <div>
              <h3 className="text-red-600 mt-2">3. Fehler & OOP</h3>
              <ul className="pl-4">
                <li><code>try: ... except ValueError: ...</code></li>
                <li><code>class Auto:</code></li>
                <li><code>def __init__(self, marke): self.marke = marke</code></li>
                <li><code>self.__privat = 123</code> (Private Attribute)</li>
                <li><code>class Kind(Eltern): ... super().__init__()</code></li>
                <li><code>def __add__(self, other):</code> (Operator Overloading)</li>
              </ul>
            </div>
            <div>
              <h3 className="text-green-600 mt-2">4. Pandas & Plotting</h3>
              <ul className="pl-4">
                <li><code>df[df["spalte"] &gt; 10]</code> (Filtern)</li>
                <li><code>df.groupby("kategorie").mean()</code></li>
                <li><code>np.linspace(start, ende, anzahl)</code></li>
                <li><code>plt.plot(x, y)</code> (Linie)</li>
                <li><code>plt.scatter(x, y, c="red", s=10)</code> (Punkte)</li>
              </ul>
            </div>
            <div>
              <h3 className="text-purple-600 mt-2">5. GUI & Netzwerk</h3>
              <ul className="pl-4">
                <li><code>btn = tk.Button(root, command=funktion)</code> (ohne ())</li>
                <li><code>btn.grid(row=0, column=1)</code> (Raster-Layout)</li>
                <li><code>@app.route("/api")</code> (Flask)</li>
                <li><code>request.form["feld"]</code> (Flask POST Daten)</li>
                <li><code>s.connect(("ip", port))</code> (Sockets)</li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      <section>
        <h2>Abschlusstest: Mix-Aufgaben</h2>
        <p>Löse die folgenden Aufgaben, um zu beweisen, dass du bereit für die Prüfung bist!</p>

        <h3>Task 1: Der unzerstörbare Taschenrechner</h3>
        <p>Schreibe eine Funktion, die zwei Zahlen teilt, aber niemals abstürzt (Fehlerbehandlung). Nutze sie in einer While-Schleife.</p>
        <PythonEditor initialCode={`def sicheres_teilen(a, b):
    # TODO: Versuche a / b zurückzugeben.
    # Wenn b == 0 ist (ZeroDivisionError), returne "Fehler: Division durch 0"
    # Wenn a oder b Strings sind (TypeError), returne "Fehler: Nur Zahlen erlaubt"
    pass

# Test-Fälle (sollen alle ohne Programmabsturz laufen!)
print(sicheres_teilen(10, 2))
print(sicheres_teilen(10, 0))
print(sicheres_teilen("hallo", 5))
`} />

        <h3 className="mt-8">Task 2: Objektorientierte Warteschlange</h3>
        <p>Kombiniere Listen-Methoden mit OOP. Erstelle eine Klasse <code>KundenQueue</code>, die eine Liste privat kapselt.</p>
        <PythonEditor initialCode={`class KundenQueue:
    def __init__(self):
        # TODO: Erstelle ein privates Attribut __kunden als leere Liste.
        pass

    def anstellen(self, name):
        # TODO: Hänge den Namen hinten an die Liste an.
        pass

    def bedienen(self):
        # TODO: Wenn die Liste nicht leer ist, entferne den ersten (pop(0)) und returne ihn.
        # Wenn die Liste leer ist, returne "Niemand da".
        pass

# Teste deine Klasse:
q = KundenQueue()
q.anstellen("Anna")
q.anstellen("Bernd")
print("Bedient wird:", q.bedienen()) # Sollte Anna sein
print("Bedient wird:", q.bedienen()) # Sollte Bernd sein
print("Bedient wird:", q.bedienen()) # Sollte "Niemand da" sein
`} />

        <h3 className="mt-8">Task 3: Daten filtern & plotten (Logik)</h3>
        <p>Kombiniere List Comprehensions (oder for-Schleifen) mit der Logik aus Pandas/Matplotlib (ohne die echten Bibliotheken zu importieren).</p>
        <PythonEditor initialCode={`# Gegeben: Eine Liste von Dictionaries (simuliert einen DataFrame)
daten = [
    {"name": "Max", "punkte": 40},
    {"name": "Anna", "punkte": 95},
    {"name": "Tom", "punkte": 20},
    {"name": "Lisa", "punkte": 88}
]

# TODO: Filtere die Liste, sodass nur Personen mit punkte >= 50 übrig bleiben.
# Extrahiere nur ihre Namen in eine neue Liste 'beste_schueler'.
# Nutze dafür idealerweise eine List Comprehension.
beste_schueler = []

print("Bestanden haben:", beste_schueler) # Erwartet: ['Anna', 'Lisa']
`} />

        <div className="mt-12 p-6 bg-green-100 border border-green-400 text-green-900 rounded-lg text-center">
          <h2 className="mt-0 text-green-800">Herzlichen Glückwunsch!</h2>
          <p className="mb-0">Wenn du diese Aufgaben lösen kannst, bist du bestens auf deine Prüfung vorbereitet. Viel Erfolg!</p>
        </div>
      </section>
    </div>
  );
}
