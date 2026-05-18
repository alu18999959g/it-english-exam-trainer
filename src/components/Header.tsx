import React from 'react';
import type { AppView } from '../types/question';

interface HeaderProps {
  currentView: AppView;
  setView: (view: AppView) => void;
}

export const Header: React.FC<HeaderProps> = ({ currentView, setView }) => {
  return (
    <header className="w-full bg-slate-900/80 backdrop-blur-md border-b border-slate-800 sticky top-0 z-50 transition-all duration-300">
      <div className="max-w-6xl mx-auto px-4 py-4 flex flex-col sm:flex-row items-center justify-between gap-4">
        
        {/* Logo / Title */}
        <div 
          onClick={() => setView('home')} 
          className="flex items-center gap-3 cursor-pointer group"
        >
          <div className="w-10 h-10 rounded-xl bg-blue-600 flex items-center justify-center font-bold text-white shadow-md shadow-blue-900/30 group-hover:scale-105 transition-all">
            IT
          </div>
          <div>
            <h1 className="text-xl font-extrabold tracking-tight bg-gradient-to-r from-blue-400 to-indigo-300 bg-clip-text text-transparent">
              IT English Exam Trainer
            </h1>
            <p className="text-xs text-slate-400">Oposiciones de Informática</p>
          </div>
        </div>

        {/* Navigation / Mode selectors */}
        <nav className="flex flex-wrap justify-center gap-2">
          <button
            onClick={() => setView('home')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold tracking-wide transition-all uppercase ${
              currentView === 'home'
                ? 'bg-blue-600/20 text-blue-400 border border-blue-500/30 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'
            }`}
          >
            Inicio
          </button>
          
          <button
            onClick={() => setView('reading')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold tracking-wide transition-all uppercase ${
              currentView === 'reading'
                ? 'bg-indigo-600/20 text-indigo-400 border border-indigo-500/30 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'
            }`}
          >
            Reading
          </button>

          <button
            onClick={() => setView('listening')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold tracking-wide transition-all uppercase ${
              currentView === 'listening'
                ? 'bg-pink-600/20 text-pink-400 border border-pink-500/30 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'
            }`}
          >
            Listening
          </button>

          <button
            onClick={() => setView('exam')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold tracking-wide transition-all uppercase ${
              currentView === 'exam'
                ? 'bg-red-600/20 text-red-400 border border-red-500/30 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'
            }`}
          >
            Modo Examen
          </button>

          <button
            onClick={() => setView('stats')}
            className={`px-3 py-1.5 rounded-lg text-xs font-semibold tracking-wide transition-all uppercase ${
              currentView === 'stats'
                ? 'bg-emerald-600/20 text-emerald-400 border border-emerald-500/30 shadow-sm'
                : 'text-slate-400 hover:text-slate-200 border border-transparent'
            }`}
          >
            Estadísticas
          </button>
        </nav>
      </div>
    </header>
  );
};
