import React from 'react';
import type { QuestionType } from '../types/question';

interface ModeSelectorProps {
  selectedMode: QuestionType;
  onChange: (mode: QuestionType) => void;
}

export const ModeSelector: React.FC<ModeSelectorProps> = ({ selectedMode, onChange }) => {
  return (
    <div className="flex bg-slate-950 p-1.5 rounded-xl border border-slate-800/80 shadow-inner max-w-sm mx-auto">
      <button
        onClick={() => onChange('reading')}
        className={`flex-1 flex items-center justify-center gap-2 py-2 px-4 rounded-lg text-sm font-bold transition-all ${
          selectedMode === 'reading'
            ? 'bg-indigo-600 text-white shadow'
            : 'text-slate-400 hover:text-slate-200'
        }`}
      >
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
        </svg>
        Practicar Reading
      </button>
      <button
        onClick={() => onChange('listening')}
        className={`flex-1 flex items-center justify-center gap-2 py-2 px-4 rounded-lg text-sm font-bold transition-all ${
          selectedMode === 'listening'
            ? 'bg-pink-600 text-white shadow'
            : 'text-slate-400 hover:text-slate-200'
        }`}
      >
        <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
        </svg>
        Practicar Listening
      </button>
    </div>
  );
};
