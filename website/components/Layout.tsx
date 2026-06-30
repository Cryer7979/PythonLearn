import Link from 'next/link';

export default function Layout({ children }: { children: React.ReactNode }) {
  const lectures = Array.from({ length: 12 }, (_, i) => i);

  return (
    <div className="flex min-h-screen bg-gray-50 text-gray-900 font-sans">
      <nav className="w-64 bg-white border-r border-gray-200 p-6 flex flex-col gap-4 fixed h-full overflow-y-auto">
        <h1 className="text-xl font-bold text-blue-600 mb-4">Python Kurs</h1>
        <div className="flex flex-col gap-2">
          <Link href="/" className="hover:text-blue-500 font-medium">Startseite</Link>
          <div className="mt-4 mb-2 font-semibold text-gray-500 text-sm uppercase tracking-wider">Vorlesungen</div>
          {lectures.map(i => (
            <Link key={i} href={`/vorlesung/${i}`} className="hover:text-blue-500 py-1">
              Vorlesung {i}
            </Link>
          ))}
          <div className="mt-4 mb-2 font-semibold text-gray-500 text-sm uppercase tracking-wider">Prüfungsvorbereitung</div>
          <Link href="/pruefung" className="hover:text-blue-500 py-1 bg-blue-50 text-blue-700 px-2 rounded -mx-2">
            Finals (Mock Exam)
          </Link>
        </div>
      </nav>
      <main className="ml-64 flex-1 p-10 max-w-5xl mx-auto">
        {children}
      </main>
    </div>
  );
}
