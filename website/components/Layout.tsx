"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';

export default function Layout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  const blocks = [
    { id: 'block1', name: '1. Grundlagen & Datentypen' },
    { id: 'block2', name: '2. Kontrollstrukturen & Funktionen' },
    { id: 'block3', name: '3. Fehlerbehandlung & OOP' },
    { id: 'block4', name: '4. Pandas & Matplotlib' },
    { id: 'block5', name: '5. GUI, Web & Sockets' },
  ];

  return (
    <div className="flex min-h-screen bg-gray-50 text-gray-900 font-sans">
      <nav className="w-72 bg-white border-r border-gray-200 p-6 flex flex-col gap-4 fixed h-full overflow-y-auto">
        <h1 className="text-2xl font-bold text-blue-600 mb-4">Python Prüfungsvorbereitung</h1>
        <div className="flex flex-col gap-2">
          <Link
            href="/"
            className={`px-3 py-2 rounded-md transition-colors ${pathname === '/' ? 'bg-blue-100 text-blue-700 font-semibold' : 'hover:bg-gray-100'}`}
          >
            Startseite
          </Link>

          <div className="mt-4 mb-2 font-semibold text-gray-500 text-xs uppercase tracking-wider">Themenblöcke</div>
          {blocks.map(block => (
            <Link
              key={block.id}
              href={`/${block.id}`}
              className={`px-3 py-2 rounded-md transition-colors text-sm ${pathname === `/${block.id}` ? 'bg-blue-100 text-blue-700 font-semibold' : 'hover:bg-gray-100'}`}
            >
              {block.name}
            </Link>
          ))}

          <div className="mt-4 mb-2 font-semibold text-gray-500 text-xs uppercase tracking-wider">Abschlusstest</div>
          <Link
            href="/finals"
            className={`px-3 py-2 rounded-md transition-colors font-medium text-sm ${pathname === '/finals' ? 'bg-red-100 text-red-700' : 'bg-red-50 text-red-600 hover:bg-red-100'}`}
          >
            Finals (Gesamtprüfung)
          </Link>
        </div>
      </nav>
      <main className="ml-72 flex-1 p-10 max-w-5xl mx-auto">
        {children}
      </main>
    </div>
  );
}
