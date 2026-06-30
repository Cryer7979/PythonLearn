"use client";

import React, { useState, useEffect, useRef } from 'react';
import Editor from '@monaco-editor/react';

// Using a custom hook or global load for pyodide
declare global {
  interface Window {
    loadPyodide: any;
    pyodide: any;
  }
}

interface PythonEditorProps {
  initialCode?: string;
}

export default function PythonEditor({ initialCode = '# Write your code here\nprint("Hello World!")' }: PythonEditorProps) {
  const [code, setCode] = useState(initialCode);
  const [output, setOutput] = useState<string>('');
  const [isReady, setIsReady] = useState(false);
  const [isRunning, setIsRunning] = useState(false);

  useEffect(() => {
    // Dynamically load pyodide script
    if (!document.getElementById('pyodide-script')) {
      const script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/pyodide/v0.25.0/full/pyodide.js';
      script.id = 'pyodide-script';
      script.async = true;
      script.onload = async () => {
        const pyodide = await window.loadPyodide();
        window.pyodide = pyodide;
        setIsReady(true);
      };
      document.body.appendChild(script);
    } else if (window.pyodide) {
      setIsReady(true);
    } else {
      // script is loading
      const interval = setInterval(() => {
        if (window.pyodide) {
          setIsReady(true);
          clearInterval(interval);
        }
      }, 500);
    }
  }, []);

  const runCode = async () => {
    if (!window.pyodide || !isReady) return;
    setIsRunning(true);
    setOutput('');

    // Redirect stdout to capture print statements
    window.pyodide.setStdout({ batched: (msg: string) => setOutput((prev) => prev + msg + '\n') });
    window.pyodide.setStderr({ batched: (msg: string) => setOutput((prev) => prev + msg + '\n') });

    try {
      await window.pyodide.runPythonAsync(code);
    } catch (err: any) {
      setOutput((prev) => prev + err.toString() + '\n');
    } finally {
      setIsRunning(false);
    }
  };

  return (
    <div className="flex flex-col gap-4 w-full border rounded-lg overflow-hidden shadow-sm bg-white mt-4">
      <div className="bg-gray-100 p-2 border-b flex justify-between items-center">
        <span className="font-semibold text-gray-700 px-2">Interaktiver Python Editor</span>
        <button
          onClick={runCode}
          disabled={!isReady || isRunning}
          className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-1.5 rounded disabled:opacity-50 transition-colors"
        >
          {!isReady ? 'Lade Umgebung...' : isRunning ? 'Läuft...' : 'Ausführen'}
        </button>
      </div>
      <div className="h-64 w-full">
        <Editor
          height="100%"
          defaultLanguage="python"
          value={code}
          onChange={(value) => setCode(value || '')}
          options={{
            minimap: { enabled: false },
            fontSize: 14,
            scrollBeyondLastLine: false,
          }}
        />
      </div>
      <div className="bg-gray-900 text-green-400 p-4 font-mono text-sm min-h-[100px] whitespace-pre-wrap rounded-b-lg">
        {output || 'Output erscheint hier...'}
      </div>
    </div>
  );
}
