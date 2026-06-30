import PythonEditor from '../../components/PythonEditor';

export default function Block2() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>2. Kontrollstrukturen & Funktionen</h1>

      <section>
        <h2>Wissen vermitteln (Tutorial)</h2>

        <h3>Bedingungen (if / elif / else)</h3>
        <p>Mit Bedingungen steuerst du den Ablauf. <code>if</code> prüft eine Bedingung. Falls sie nicht zutrifft, prüft <code>elif</code> eine weitere. <code>else</code> fängt alle anderen Fälle ab. Die Reihenfolge ist extrem wichtig!</p>

        <h3>Schleifen</h3>
        <ul>
          <li><b>while-Schleifen:</b> Wiederholen Code solange eine Bedingung wahr ist. Nützlich für Input-Validierung (Benutzer solange fragen, bis die Eingabe stimmt). Mit <code>break</code> kannst du eine Endlosschleife (<code>while True:</code>) gezielt abbrechen.</li>
          <li><b>for-Schleifen:</b> Iterieren über Sequenzen. Sehr oft in Kombination mit <code>range(start, ende, schrittweite)</code> genutzt (wobei 'ende' exklusiv ist!).</li>
          <li><b>List Comprehensions:</b> Ein kompakter Weg, um Listen in einer Zeile zu erstellen, z.B. <code>[x**2 for x in range(11)]</code>.</li>
        </ul>

        <h3>Funktionen</h3>
        <p>Mit <code>def funktionsname(parameter):</code> definierst du wiederverwendbaren Code. <code>return</code> gibt einen Wert zurück und bricht die Funktion sofort ab.</p>
        <ul>
          <li><b>Default-Werte:</b> Parameter können Standardwerte haben, z.B. <code>def hallo(name="Welt"):</code>.</li>
          <li><b>Variable Parameter (<code>*args</code>):</b> Erlaubt beliebig viele Argumente, die als Tupel in der Funktion ankommen.</li>
        </ul>
      </section>

      <section className="my-8">
        <div className="bg-blue-50 border-l-4 border-blue-400 p-6 rounded-r-lg shadow-sm">
          <h2 className="text-blue-800 mt-0">Cheat Sheet: Kontrollstrukturen</h2>
          <pre className="bg-white p-4 rounded text-sm text-gray-800 border border-blue-200">
{`# If / Elif / Else
x = 10
if x > 15:
    print("Größer")
elif x > 5:
    print("Mittel") # Wird ausgeführt
else:
    print("Klein")

# For-Schleife mit range (1 bis 4)
for i in range(1, 5, 1):
    pass

# While-Schleife mit break
while True:
    eingabe = "ok" # z.B. input()
    if eingabe == "ok":
        break # Bricht aus der Schleife aus

# List Comprehension (Quadratzahlen 0 bis 10)
quadrate = [x**2 for x in range(11)]

# Funktionen
def berechne(a, b=2, *args):
    # a ist Pflicht, b hat Default 2,
    # args fängt weitere Werte auf
    return a * b
`}
          </pre>
        </div>
      </section>

      <section>
        <h2>Wissen abfragen (Interaktiv)</h2>

        <h3>Task 1: Telefonbuch-Menü & Alters-Abfrage</h3>
        <p>In Pyodide ist <code>input()</code> im Browser oft schwierig (blockierend). Wir simulieren die Eingabe stattdessen mit einer vorgegebenen Variablen.</p>
        <PythonEditor initialCode={`# Simulation: Der Benutzer hat '3' eingegeben
menue_eingabe = "3"

# TODO: Nutze if/elif/else. Bei 1 printe "Hinzufügen", bei 2 "Suchen", bei 3 "Löschen", sonst "Ungültig".


# Simulation einer fehlerhaften und dann korrekten Eingabe für eine while-Schleife:
eingaben = ["-5", "150", "25"]
index = 0
while True:
    # Wir holen uns die nächste "Eingabe"
    alter_str = eingaben[index]
    index += 1

    alter = int(alter_str)
    # TODO: Prüfe ob alter zwischen 0 und 120 (inklusive) ist.
    # Wenn ja, printe "Gültiges Alter", brich die Schleife mit 'break' ab.
    # Wenn nein, printe "Ungültig, versuche nochmal".

`} />

        <h3 className="mt-8">Task 2: Fakultät (for-Schleife) & Primzahl-Funktion</h3>
        <p>Berechne die Fakultät von 5 (5! = 1 * 2 * 3 * 4 * 5) und schreibe eine Funktion, die prüft, ob eine Zahl prim ist.</p>
        <PythonEditor initialCode={`n = 5
fakultaet = 1
# TODO: Nutze eine for-Schleife mit range, um die Fakultät von n zu berechnen. Printe das Ergebnis (sollte 120 sein).


def is_prime(zahl):
    # TODO: Schreibe Logik, um zu prüfen ob 'zahl' prim ist.
    # Nutze 'return False' sobald du einen Teiler findest, sonst 'return True'.
    # (Zahlen < 2 sind keine Primzahlen)
    pass

# Teste die Funktion
print("Ist 7 prim?", is_prime(7))   # Erwartet: True
print("Ist 10 prim?", is_prime(10)) # Erwartet: False
`} />
      </section>
    </div>
  );
}
