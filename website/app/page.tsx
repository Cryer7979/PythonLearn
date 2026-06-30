export default function Home() {
  return (
    <div className="prose lg:prose-xl max-w-none">
      <h1>Willkommen zur Python-Prüfungsvorbereitung!</h1>
      <p>
        Diese Web-App wurde entwickelt, um dich optimal auf deine Python-Prüfung vorzubereiten.
        Sie fokussiert sich auf das grundlegende Verständnis und die praxisnahe Anwendung.
      </p>
      <h2>Wie ist die App aufgebaut?</h2>
      <p>Jeder der 5 Themenblöcke ist in drei Sektionen unterteilt:</p>
      <ul>
        <li><b>Wissen vermitteln (Tutorial):</b> Kurze, verständliche Erklärungen der wichtigsten Konzepte.</li>
        <li><b>Cheat Sheet:</b> Eine kompakte, visuell hervorgehobene Zusammenfassung zum schnellen Nachschlagen.</li>
        <li><b>Wissen abfragen (Interaktiv):</b> Interaktive Übungen mit einem integrierten Python-Editor, in dem du Code schreiben und ausführen kannst.</li>
      </ul>
      <h2>Abschlusstest</h2>
      <p>
        Wenn du alle Blöcke durchgearbeitet hast, wartet unter <b>Finals (Gesamtprüfung)</b> ein Mix aus verschiedenen Aufgaben quer durch alle Themen als ultimativer Abschlusstest auf dich!
      </p>
      <div className="mt-8 p-4 bg-blue-50 border border-blue-200 rounded-lg text-blue-800">
        <p className="m-0 font-semibold">Tipp:</p>
        <p className="m-0">Wähle links im Menü einen Themenblock aus, um direkt zu starten!</p>
      </div>
    </div>
  );
}
