import React from 'react';
import type { AppView, Stats } from '../types/question';

interface HomeProps {
  setView: (view: AppView) => void;
  stats: Stats;
}

export const Home: React.FC<HomeProps> = ({ setView, stats }) => {
  const successRate = stats.totalAnswered > 0 
    ? Math.round((stats.correctAnswers / stats.totalAnswered) * 100)
    : 0;

  return (
    <div className="max-w-4xl mx-auto px-4 py-8 animate-fade-in">
      {/* Hero section */}
      <div className="text-center mb-12">
        <div className="inline-flex items-center justify-center p-2 bg-blue-600/10 border border-blue-500/20 rounded-2xl mb-4">
          <span className="text-xs font-bold uppercase tracking-widest text-blue-400 px-3">
            Preparación Oficial
          </span>
        </div>
        <h2 className="text-4xl md:text-5xl font-black tracking-tight text-white mb-4">
          IT English <span className="bg-gradient-to-r from-blue-400 via-indigo-400 to-purple-400 bg-clip-text text-transparent">Exam Trainer</span>
        </h2>
        <p className="text-lg md:text-xl text-slate-400 max-w-2xl mx-auto font-medium">
          Entrenamiento avanzado de inglés técnico para oposiciones del Estado (TIC A1, A2, C1).
        </p>
      </div>

      {/* Main Grid Options */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
        
        {/* Practicar Reading */}
        <div 
          onClick={() => setView('reading')}
          className="group relative overflow-hidden rounded-2xl border border-slate-800 bg-slate-900/40 p-6 cursor-pointer hover:border-indigo-500/40 hover:bg-slate-900/60 hover:shadow-2xl hover:shadow-indigo-500/5 transition-all duration-300"
        >
          <div className="absolute top-0 right-0 w-24 h-24 bg-gradient-to-bl from-indigo-600/20 to-transparent rounded-bl-full pointer-events-none transition-transform group-hover:scale-110"></div>
          <div className="flex items-center gap-4 mb-4">
            <div className="w-12 h-12 rounded-xl bg-indigo-600/20 flex items-center justify-center text-indigo-400 group-hover:scale-110 transition-transform">
              <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
              </svg>
            </div>
            <h3 className="text-xl font-bold text-slate-100 group-hover:text-indigo-400 transition-colors">
              Practicar Reading
            </h3>
          </div>
          <p className="text-slate-400 text-sm leading-relaxed mb-4">
            Lee y comprende textos técnicos sobre bases de datos, redes, ciberseguridad, legislación y normativas públicas.
          </p>
          <span className="inline-flex items-center text-xs font-semibold text-indigo-400 group-hover:underline">
            Comenzar lectura &rarr;
          </span>
        </div>

        {/* Practicar Listening */}
        <div 
          onClick={() => setView('listening')}
          className="group relative overflow-hidden rounded-2xl border border-slate-800 bg-slate-900/40 p-6 cursor-pointer hover:border-pink-500/40 hover:bg-slate-900/60 hover:shadow-2xl hover:shadow-pink-500/5 transition-all duration-300"
        >
          <div className="absolute top-0 right-0 w-24 h-24 bg-gradient-to-bl from-pink-600/20 to-transparent rounded-bl-full pointer-events-none transition-transform group-hover:scale-110"></div>
          <div className="flex items-center gap-4 mb-4">
            <div className="w-12 h-12 rounded-xl bg-pink-600/20 flex items-center justify-center text-pink-400 group-hover:scale-110 transition-transform">
              <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
              </svg>
            </div>
            <h3 className="text-xl font-bold text-slate-100 group-hover:text-pink-400 transition-colors">
              Practicar Listening
            </h3>
          </div>
          <p className="text-slate-400 text-sm leading-relaxed mb-4">
            Entrena el oído con locución en inglés por síntesis de voz, con velocidades de reproducción regulables para el examen.
          </p>
          <span className="inline-flex items-center text-xs font-semibold text-pink-400 group-hover:underline">
            Escuchar ahora &rarr;
          </span>
        </div>

        {/* Modo Examen */}
        <div 
          onClick={() => setView('exam')}
          className="group relative overflow-hidden rounded-2xl border border-slate-800 bg-slate-900/40 p-6 cursor-pointer hover:border-red-500/40 hover:bg-slate-900/60 hover:shadow-2xl hover:shadow-red-500/5 transition-all duration-300"
        >
          <div className="absolute top-0 right-0 w-24 h-24 bg-gradient-to-bl from-red-600/20 to-transparent rounded-bl-full pointer-events-none transition-transform group-hover:scale-110"></div>
          <div className="flex items-center gap-4 mb-4">
            <div className="w-12 h-12 rounded-xl bg-red-600/20 flex items-center justify-center text-red-400 group-hover:scale-110 transition-transform">
              <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h3 className="text-xl font-bold text-slate-100 group-hover:text-red-400 transition-colors">
              Modo Examen
            </h3>
          </div>
          <p className="text-slate-400 text-sm leading-relaxed mb-4">
            Simula un examen real de oposición. Preguntas aleatorias de reading y listening con temporizador y revisión final.
          </p>
          <span className="inline-flex items-center text-xs font-semibold text-red-400 group-hover:underline">
            Comenzar simulacro &rarr;
          </span>
        </div>

        {/* Estadísticas */}
        <div 
          onClick={() => setView('stats')}
          className="group relative overflow-hidden rounded-2xl border border-slate-800 bg-slate-900/40 p-6 cursor-pointer hover:border-emerald-500/40 hover:bg-slate-900/60 hover:shadow-2xl hover:shadow-emerald-500/5 transition-all duration-300"
        >
          <div className="absolute top-0 right-0 w-24 h-24 bg-gradient-to-bl from-emerald-600/20 to-transparent rounded-bl-full pointer-events-none transition-transform group-hover:scale-110"></div>
          <div className="flex items-center gap-4 mb-4">
            <div className="w-12 h-12 rounded-xl bg-emerald-600/20 flex items-center justify-center text-emerald-400 group-hover:scale-110 transition-transform">
              <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 3.055A9.001 9.001 0 1020.945 13H11V3.055z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M20.488 9H15V3.512A9.025 9.025 0 0120.488 9z" />
              </svg>
            </div>
            <h3 className="text-xl font-bold text-slate-100 group-hover:text-emerald-400 transition-colors">
              Estadísticas y Progreso
            </h3>
          </div>
          <p className="text-slate-400 text-sm leading-relaxed mb-4">
            Revisa tu historial, tasa de acierto, debilidades en vocabulario y tu mejor nota en simulacros de examen.
          </p>
          <span className="inline-flex items-center text-xs font-semibold text-emerald-400 group-hover:underline">
            Ver estadísticas &rarr;
          </span>
        </div>

      </div>

      {/* Quick Dashboard Stat */}
      {stats.totalAnswered > 0 && (
        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 flex flex-col md:flex-row items-center justify-between gap-6">
          <div>
            <h4 className="text-lg font-bold text-slate-200 mb-1">Tu Progreso Actual</h4>
            <p className="text-xs text-slate-400">Última sesión: {stats.lastSessionDate}</p>
          </div>
          <div className="flex gap-8 items-center">
            <div className="text-center">
              <span className="block text-2xl font-black text-blue-400">{stats.totalAnswered}</span>
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500">Preguntas</span>
            </div>
            <div className="text-center">
              <span className="block text-2xl font-black text-emerald-400">{successRate}%</span>
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500">Aciertos</span>
            </div>
            <div className="text-center">
              <span className="block text-2xl font-black text-red-400">{stats.bestExamScore}%</span>
              <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500">Mejor Examen</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
