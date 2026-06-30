import PythonEditor from '../../components/PythonEditor';

export default function Block1() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>1. Grundlagen & Datentypen</h1>

      <section>
        <h2>Wissen vermitteln (Tutorial)</h2>
        <p>
          In diesem Block geht es um die grundlegenden Bausteine von Python.
        </p>

        <h3>Mathematische Operationen</h3>
        <ul>
          <li><b>Modulo (<code>%</code>):</b> Gibt den Rest einer Division zurück. Nützlich, um zu prüfen, ob eine Zahl gerade ist (<code>x % 2 == 0</code>).</li>
          <li><b>Potenzierung (<code>**</code>):</b> Rechnet "hoch", z.B. <code>2**3</code> ist 8.</li>
        </ul>

        <h3>Strings (Text)</h3>
        <ul>
          <li><b>String-Slicing:</b> Schneidet Teile eines Strings heraus, z.B. <code>text[0:4]</code>.</li>
          <li><b>Dynamisches Suchen:</b> <code>text.find("suchbegriff")</code> gibt die Position des ersten Vorkommens zurück oder <code>-1</code>, falls nicht gefunden.</li>
        </ul>

        <h3>Datenstrukturen</h3>
        <ul>
          <li><b>Listen (<code>list</code>):</b> Geordnete Sammlungen. Mit <code>.append(wert)</code> hängst du etwas an. Mit <code>.pop(0)</code> entfernst du das erste Element – perfekt für eine Warteschlange (Queue).</li>
          <li><b>Dictionaries (<code>dict</code>):</b> Schlüssel-Wert-Paare (Key-Value). Zuweisung per <code>mein_dict["Schlüssel"] = Wert</code>. Ideal z.B. für ein Telefonbuch.</li>
          <li><b>Sets (<code>set</code>):</b> Ungeordnete Sammlungen für <i>eindeutige</i> Elemente. Du kannst Mengenoperationen wie Differenz (<code>-</code>) nutzen (z.B. <code>menge_a - menge_b</code>).</li>
        </ul>

        <h3>Eingaben (Input)</h3>
        <p>Die <code>input()</code> Funktion liest immer Text ein (String). Um damit zu rechnen, musst du ihn umwandeln (casten), z.B. <code>int()</code> für ganze Zahlen oder <code>float()</code> für Kommazahlen.</p>
      </section>

      <section className="my-8">
        <div className="bg-yellow-50 border-l-4 border-yellow-400 p-6 rounded-r-lg shadow-sm">
          <h2 className="text-yellow-800 mt-0">Cheat Sheet: Grundlagen</h2>
          <pre className="bg-white p-4 rounded text-sm text-gray-800 border border-yellow-200">
{`# Mathematik
rest = 10 % 3         # Modulo (Rest: 1)
potenz = 2 ** 3       # Potenzierung (Ergebnis: 8)

# Strings
s = "Hallo Welt"
teil = s[0:5]         # "Hallo" (Slicing)
pos = s.find(" ")     # Position des Leerzeichens

# Datenstrukturen
# Liste (Queue-Verhalten)
queue = []
queue.append("Kunde 1") # Hinten anstellen
queue.pop(0)            # Vorne abarbeiten

# Dictionary (Key-Value)
telefonbuch = {}
telefonbuch["Max"] = "01234"

# Sets
vokale = {"a", "e", "i", "o", "u"}
buchstaben = {"a", "b", "c"}
konsonanten = buchstaben - vokale # Differenz

# Input casten
alter_str = "25"
alter_int = int(alter_str)  # Cast String -> Integer`}
          </pre>
        </div>
      </section>

      <section>
        <h2>Wissen abfragen (Interaktiv)</h2>
        <p>Löse die folgenden Tasks, indem du den Code vervollständigst und auf <b>Ausführen</b> klickst.</p>

        <h3>Task 1: Gerade oder Ungerade? & BMI Rechner</h3>
        <p>Schreibe Code, der prüft, ob die Zahl <code>zahl</code> gerade ist. Berechne außerdem den BMI aus <code>gewicht</code> und <code>groesse</code> und printe beide Ergebnisse.</p>
        <PythonEditor initialCode={`zahl = 15
# TODO: Prüfe ob 'zahl' gerade ist (nutze Modulo) und printe True oder False


gewicht = 80 # in kg
groesse = 1.80 # in m
# TODO: Berechne den BMI (Gewicht / Größe^2) und printe ihn
`} />

        <h3 className="mt-8">Task 2: Strings und Warteschlange</h3>
        <p>Schneide den Vornamen aus dem String heraus und simuliere eine Warteschlange.</p>
        <PythonEditor initialCode={`name = "Max Mustermann"
# TODO: Finde die Position des ersten Leerzeichens und schneide den Vornamen aus. Printe ihn.


queue = ["Anna", "Bernd", "Clara"]
# TODO: Ein neuer Kunde "Dieter" stellt sich an (append).
# TODO: Der erste Kunde wird bedient und verlässt die Schlange (pop). Printe die restliche Schlange.
`} />

        <h3 className="mt-8">Task 3: Sets und Dictionaries</h3>
        <p>Filtere Vokale und erstelle einen Telefonbuch-Eintrag.</p>
        <PythonEditor initialCode={`vokale = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}
buchstaben = set("Hallo Welt")
# TODO: Finde alle Buchstaben, die KEINE Vokale sind (Mengenoperation Differenz) und printe sie.


telefonbuch = {}
# TODO: Erstelle einen Eintrag für "Max" mit der Nummer "12345" und printe das dict.
`} />
      </section>
    </div>
  );
}
