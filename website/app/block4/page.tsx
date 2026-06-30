import PythonEditor from '../../components/PythonEditor';

export default function Block4() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>4. Pandas & Matplotlib</h1>

      <section>
        <h2>Wissen vermitteln (Tutorial)</h2>

        <h3>Pandas (Datenanalyse)</h3>
        <p>Pandas ist die Standard-Bibliothek für Tabellen-Daten in Python. Die Hauptstruktur ist der <b>DataFrame</b> (ähnlich wie eine Excel-Tabelle).</p>
        <ul>
          <li><b>Filtern:</b> Du kannst Bedingungen in eckige Klammern schreiben, z.B. <code>df[df["magnesium"] &gt; 150]</code>, um nur die Zeilen zu behalten, bei denen die Spalte "magnesium" größer 150 ist.</li>
          <li><b>Gruppieren:</b> Mit <code>.groupby("Spalte")</code> kannst du Daten anhand von Kategorien zusammenfassen und dann z.B. den Mittelwert (<code>.mean()</code>) berechnen.</li>
          <li><b>Speichern/Laden:</b> Mit <code>.to_csv("datei.csv")</code> speicherst du den DataFrame.</li>
        </ul>

        <h3>Matplotlib (Visualisierung)</h3>
        <p>Zum Plotten (Zeichnen von Graphen) wird oft <code>matplotlib.pyplot</code> (meist als <code>plt</code> importiert) genutzt.</p>
        <ul>
          <li><b>Linien plotten (<code>plt.plot(x, y)</code>):</b> Zeichnet eine Linie durch die x/y-Koordinaten. Damit Kurven flüssig aussehen, nutzt man <code>numpy.linspace(start, ende, anzahl)</code> für viele kleine Stützstellen.</li>
          <li><b>Punktwolken (<code>plt.scatter(x, y)</code>):</b> Zeichnet einzelne Punkte. Du kannst Zusatzparameter für Farbe (<code>c=...</code>) und Größe (<code>s=...</code>) mitgeben.</li>
        </ul>
      </section>

      <section className="my-8">
        <div className="bg-green-50 border-l-4 border-green-400 p-6 rounded-r-lg shadow-sm">
          <h2 className="text-green-800 mt-0">Cheat Sheet: Pandas & Matplotlib</h2>
          <pre className="bg-white p-4 rounded text-sm text-gray-800 border border-green-200">
{`import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Pandas Basics
df = pd.DataFrame({"Name": ["A", "B"], "Wert": [10, 20]})
gefiltert = df[df["Wert"] > 10]
gruppiert = df.groupby("Name").mean()
df.to_csv("out.csv")

# Numpy Linspace (für stufenlose Kurven)
x = np.linspace(0, 10, 100) # 100 Punkte von 0 bis 10

# Plotting Linien
plt.plot(x, np.sin(x))
plt.show()

# Plotting Scatter (Punktwolke)
# c=Farbe, s=Größe
plt.scatter([1,2,3], [4,5,6], c="red", s=100)
plt.show()
`}
          </pre>
        </div>
      </section>

      <section>
        <h2>Wissen abfragen (Interaktiv)</h2>
        <div className="bg-blue-100 text-blue-900 p-4 rounded mb-4 text-sm">
          <b>Hinweis zu Pyodide:</b> Im Browser-Editor sind externe Bibliotheken wie pandas und matplotlib nicht sofort geladen, bzw. das Anzeigen von Plots im Browser benötigt spezielle Setup-Schritte, die in diesem simplen Editor nicht konfiguriert sind. <b>Führe den Code trotzdem aus, um auf Syntax-Fehler zu prüfen!</b> Wir simulieren hier die reine Logik.
        </div>

        <h3>Task 1: DataFrame filtern</h3>
        <p>Wir bauen einen kleinen DataFrame und du filterst ihn.</p>
        <PythonEditor initialCode={`import pandas as pd

# Beispieldaten
daten = {
    "wein": ["Shiraz", "Merlot", "Shiraz", "Cabernet"],
    "magnesium": [120, 160, 140, 180]
}
df = pd.DataFrame(daten)

# TODO: Filtere df, sodass nur Weine mit magnesium > 150 übrig bleiben.
# Speichere das Ergebnis in der Variable 'starke_weine' und printe sie.

`} />

        <h3 className="mt-8">Task 2: Mathematische Funktion plotten (Logarithmus)</h3>
        <p>Bereite die x- und y-Daten für einen Plot vor.</p>
        <PythonEditor initialCode={`import numpy as np
# Wir tun so, als ob plt verfügbar wäre (plt.plot würde hier Fehler werfen wegen fehlender UI)

# TODO: Erstelle 50 Stützstellen zwischen 1 und 10 mit np.linspace() für die Variable 'x'.
# TODO: Berechne den natürlichen Logarithmus np.log() für jedes x und speichere es in 'y'.
# Printe die ersten 5 Werte von x und y.

`} />

        <h3 className="mt-8">Task 3: Scatterplot Logik (Formel für Größe/Farbe)</h3>
        <p>Berechne die Abhängigkeit der Farbe/Größe nach der Formel $z = 50 * (x^2 + y^2)$</p>
        <PythonEditor initialCode={`import numpy as np

# Zufällige Punkte (x und y)
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

# TODO: Berechne z nach der Formel: 50 * (x^2 + y^2).
# Beachte, dass x und y numpy Arrays sind, du kannst also einfach **2 rechnen.
# Printe das Ergebnis 'z'.

# Im echten Code würdest du jetzt aufrufen:
# plt.scatter(x, y, c=z, s=z)
`} />
      </section>
    </div>
  );
}
