import fs from 'fs';
import path from 'path';
import PythonEditor from '../../../components/PythonEditor';

// In App Router, params for static generation is via generateStaticParams
export async function generateStaticParams() {
  const lecturesPath = path.join(process.cwd(), 'data', 'lectures.json');
  const fileContents = fs.readFileSync(lecturesPath, 'utf8');
  const lectures = JSON.parse(fileContents);

  return Object.keys(lectures).map((id) => ({
    id: id,
  }));
}

export default function VorlesungPage({ params }: { params: { id: string } }) {
  const lecturesPath = path.join(process.cwd(), 'data', 'lectures.json');
  const fileContents = fs.readFileSync(lecturesPath, 'utf8');
  const lectures = JSON.parse(fileContents);
  const lecture = lectures[params.id];

  if (!lecture) {
    return <div>Vorlesung nicht gefunden.</div>;
  }

  // extract a cheat sheet from content (roughly: remove empty lines and task blocks)
  const codeLines = lecture.content.split('\n');
  const cheatSheetCode = codeLines.filter((line: string) => !line.trim().startsWith('# Task') && !line.trim().startsWith('Task')).join('\n');

  return (
    <div className="flex flex-col gap-8 w-full pb-20">
      <div>
        <h1 className="text-3xl font-bold mb-4">{lecture.title}</h1>
        <p className="text-gray-600 mb-6">
          Lerne die Inhalte dieser Vorlesung, lies dir das Cheat Sheet durch und löse anschließend die Aufgaben im interaktiven Editor unten.
        </p>
      </div>

      <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <h2 className="text-xl font-bold mb-4 text-blue-700">Cheat Sheet & Lernmaterial</h2>
        <div className="bg-gray-50 p-4 rounded-md overflow-x-auto border">
          <pre className="text-sm font-mono text-gray-800">
            <code>{cheatSheetCode}</code>
          </pre>
        </div>
      </div>

      <div className="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <h2 className="text-xl font-bold mb-4 text-green-700">Interaktive Aufgaben</h2>
        {lecture.tasks && lecture.tasks.length > 0 ? (
          <div className="flex flex-col gap-4">
            <div className="bg-green-50 p-4 rounded-md border border-green-100">
              <h3 className="font-semibold text-green-800 mb-2">Zu lösende Tasks:</h3>
              <ul className="list-disc pl-5 flex flex-col gap-2">
                {lecture.tasks.map((task: string, idx: number) => (
                  <li key={idx} className="text-sm text-gray-800 whitespace-pre-wrap">{task}</li>
                ))}
              </ul>
            </div>

            <PythonEditor initialCode={`# Schreibe deinen Code für die Tasks hier...\n\n`} />
          </div>
        ) : (
          <p className="text-gray-500">In dieser Vorlesung gibt es keine spezifischen Tasks.</p>
        )}
      </div>
    </div>
  );
}
