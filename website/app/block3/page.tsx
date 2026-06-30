import PythonEditor from '../../components/PythonEditor';

export default function Block3() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>3. Fehlerbehandlung & OOP</h1>

      <section>
        <h2>Wissen vermitteln (Tutorial)</h2>

        <h3>Fehlerbehandlung (Exceptions)</h3>
        <p>Manchmal läuft im Code etwas schief (z.B. Teilen durch Null oder Text statt Zahlen in <code>int()</code>). Anstatt dass das Programm abstürzt, kannst du Fehler mit <code>try ... except</code> abfangen.</p>
        <ul>
          <li><b>ValueError:</b> Passiert oft, wenn ein Datentyp nicht umgewandelt werden kann.</li>
          <li><b>ZeroDivisionError:</b> Passiert beim Teilen durch Null.</li>
        </ul>

        <h3>Module importieren</h3>
        <p>Python hat eine große Standardbibliothek. Mit <code>import modulname</code> lädst du sie ein. Nützlich sind z.B. <code>random</code> (für Zufall) und <code>time</code> (für Zeitfunktionen).</p>

        <h3>Objektorientierte Programmierung (OOP)</h3>
        <ul>
          <li><b>Klassen & Instanzen:</b> Eine <code>class</code> ist ein Bauplan. Objekte (Instanzen) werden nach diesem Bauplan erstellt.</li>
          <li><b>Konstruktor:</b> <code>__init__(self, ...)</code> wird aufgerufen, wenn ein Objekt erstellt wird. <code>self</code> verweist immer auf das aktuelle Objekt.</li>
          <li><b>Sichtbarkeit (Private Attribute):</b> Attribute, die mit zwei Unterstrichen <code>__</code> beginnen, sind "privat" (Name Mangling) und sollten nicht von außen direkt geändert werden.</li>
          <li><b>Vererbung:</b> Eine Kindklasse erbt von einer Elternklasse: <code>class Kind(Eltern):</code>. Mit <code>super().__init__()</code> rufst du den Konstruktor der Eltern auf.</li>
          <li><b>Magische Methoden:</b> Methoden mit <code>__</code> (z.B. <code>__add__</code>) erlauben es, Standard-Operatoren (wie <code>+</code>) für eigene Klassen zu überschreiben.</li>
        </ul>
      </section>

      <section className="my-8">
        <div className="bg-red-50 border-l-4 border-red-400 p-6 rounded-r-lg shadow-sm">
          <h2 className="text-red-800 mt-0">Cheat Sheet: Fehler & OOP</h2>
          <pre className="bg-white p-4 rounded text-sm text-gray-800 border border-red-200">
{`# Try Except
try:
    x = int("hallo") # Wirft ValueError
    y = 10 / 0       # Wirft ZeroDivisionError
except ValueError:
    print("Keine gültige Zahl!")
except ZeroDivisionError:
    print("Nicht durch Null teilen!")

# Module
import random
wahl = random.choice(["Schere", "Stein", "Papier"])

# OOP Klassen
class Hund:
    def __init__(self, name):
        self.name = name       # Public
        self.__alter = 0       # Private (Name Mangling)

    def bellen(self):
        print(f"{self.name} macht Wuff!")

# Vererbung & Magische Methoden
class Vektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        # Überschreibt den '+' Operator
        return Vektor(self.x + other.x, self.y + other.y)
`}
          </pre>
        </div>
      </section>

      <section>
        <h2>Wissen abfragen (Interaktiv)</h2>

        <h3>Task 1: Schere-Stein-Papier & Fehler abfangen</h3>
        <p>Nutze das Modul <code>random</code> und fange Fehler bei einer Division ab.</p>
        <PythonEditor initialCode={`import random

optionen = ["Schere", "Stein", "Papier"]
# TODO: Wähle zufällig ein Element aus 'optionen' mit random.choice() und printe es.


zaehler = 10
nenner_liste = [2, 0, "a"] # Wir simulieren verschiedene Eingaben

for nenner in nenner_liste:
    # TODO: Versuche den zaehler durch den nenner zu teilen und das Ergebnis zu printen.
    # Fange ZeroDivisionError und TypeError/ValueError ab und printe entsprechende Fehlermeldungen.
    pass
`} />

        <h3 className="mt-8">Task 2: Konto-Klasse (Private Attribute)</h3>
        <p>Baue eine Klasse, die einen Kontostand schützt.</p>
        <PythonEditor initialCode={`class Konto:
    def __init__(self, startguthaben):
        # TODO: Lege startguthaben in einem privaten Attribut (mit __) ab.
        pass

    def abheben(self, betrag):
        # TODO: Prüfe ob betrag <= dem Kontostand ist.
        # Wenn ja, ziehe es ab und printe "Erfolg". Wenn nein, printe "Zu wenig Geld".
        pass

# Teste die Klasse:
mein_konto = Konto(100)
mein_konto.abheben(50)  # Sollte klappen
mein_konto.abheben(100) # Sollte "Zu wenig Geld" melden
`} />

        <h3 className="mt-8">Task 3: Vektor-Addition (Magische Methoden)</h3>
        <p>Überschreibe den Plus-Operator für Vektoren.</p>
        <PythonEditor initialCode={`class Vektor2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        # TODO: Addiere die x und y Werte von self und other.
        # Gebe ein NEUES Vektor2D Objekt zurück.
        pass

    def __str__(self):
        return f"({self.x}, {self.y})"

v1 = Vektor2D(1, 2)
v2 = Vektor2D(3, 4)
# TODO: Addiere v1 und v2 mit dem '+' Operator und printe das Ergebnis (sollte (4, 6) sein).
`} />
      </section>
    </div>
  );
}
