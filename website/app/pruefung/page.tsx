import fs from 'fs';
import path from 'path';
import PythonEditor from '../../components/PythonEditor';

export default function PruefungPage() {
  const midtermPath = path.join(process.cwd(), 'data', 'midterm.json');
  const fileContents = fs.readFileSync(midtermPath, 'utf8');
  const midterm = JSON.parse(fileContents);

  return (
    <div className="flex flex-col gap-8 w-full pb-20">
      <div>
        <h1 className="text-3xl font-bold mb-4 text-purple-700">Prüfungsvorbereitung (Finals)</h1>
        <p className="text-gray-600 mb-6">
          Dies ist der Test deiner Fähigkeiten! Hier findest du alle relevanten Aufgaben aus der Test-Prüfung.
          Versuche, sie ohne Hilfe der Cheat Sheets zu lösen, um deinen Wissenstand zu überprüfen.
        </p>
      </div>

      <div className="bg-white p-6 rounded-lg shadow-sm border border-purple-200">
        <h2 className="text-xl font-bold mb-4 text-purple-700">Prüfungs-Tasks</h2>

        <div className="bg-purple-50 p-4 rounded-md border border-purple-100 mb-6">
          <ul className="flex flex-col gap-6">
            {midterm.tasks.map((task: string, idx: number) => (
              <li key={idx} className="text-sm text-gray-800 whitespace-pre-wrap border-b border-purple-200 pb-4 last:border-0 last:pb-0">
                <span className="font-semibold block mb-1">Aufgabe {idx + 1}:</span>
                {task}
              </li>
            ))}
          </ul>
        </div>

        <h3 className="font-semibold text-lg mb-2">Interaktives Terminal</h3>
        <p className="text-sm text-gray-500 mb-4">Nutze dieses Terminal, um alle oben genannten Aufgaben zu lösen.</p>
        <PythonEditor initialCode={`# Pruefungscode\n# Viel Erfolg!\n\n`} />
      </div>
    </div>
  );
}
