import React, { useState } from 'react';
import type { Stats } from '../types/question';

interface StatsPanelProps {
  stats: Stats;
  resetStats: () => void;
}

export const StatsPanel: React.FC<StatsPanelProps> = ({ stats, resetStats }) => {
  const [showConfirm, setShowConfirm] = useState(false);

  const totalAnswered = stats.totalAnswered;
  const correct = stats.correctAnswers;
  const wrong = stats.wrongAnswers;

  const successRate = totalAnswered > 0 
    ? Math.round((correct / totalAnswered) * 100)
    : 0;

  const readingTotal = stats.readingCorrect + stats.readingWrong;
  const readingRate = readingTotal > 0
    ? Math.round((stats.readingCorrect / readingTotal) * 100)
    : 0;

  const listeningTotal = stats.listeningCorrect + stats.listeningWrong;
  const listeningRate = listeningTotal > 0
    ? Math.round((stats.listeningCorrect / listeningTotal) * 100)
    : 0;

  const handleReset = () => {
    resetStats();
    setShowConfirm(false);
  };

  return (
    <div className="max-w-4xl mx-auto px-4 py-8 space-y-8 animate-fade-in">
      
      {/* Header section */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-800 pb-6">
        <div>
          <h2 className="text-3xl font-black text-white">Estadísticas de Entrenamiento</h2>
          <p className="text-sm text-slate-400">Progreso acumulado guardado localmente en este navegador.</p>
        </div>
        <div>
          {!showConfirm ? (
            <button
              onClick={() => setShowConfirm(true)}
              className="px-4 py-2 bg-red-600/10 hover:bg-red-600/30 hover:text-red-400 text-red-500 border border-red-500/20 rounded-xl text-xs font-bold transition-all"
            >
              Reiniciar Estadísticas
            </button>
          ) : (
            <div className="flex items-center gap-2 bg-slate-900 border border-red-500/30 p-2 rounded-xl">
              <span className="text-xs font-semibold text-red-400 px-2">¿Confirmar reinicio?</span>
              <button 
                onClick={handleReset} 
                className="px-3 py-1 bg-red-600 hover:bg-red-500 text-white rounded-lg text-xs font-bold transition-all shadow"
              >
                Sí
              </button>
              <button 
                onClick={() => setShowConfirm(false)} 
                className="px-3 py-1 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-lg text-xs font-medium"
              >
                No
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Main metrics grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        
        {/* Total success percentage */}
        <div className="stat-card flex flex-col items-center justify-center text-center">
          <div className="relative w-28 h-28 flex items-center justify-center mb-4">
            <svg className="w-full h-full transform -rotate-90" viewBox="0 0 100 100">
              <circle 
                cx="50" cy="50" r="40" 
                className="stroke-slate-800" 
                strokeWidth="8" fill="transparent" 
              />
              <circle 
                cx="50" cy="50" r="40" 
                className="stroke-blue-500 transition-all duration-1000 ease-out" 
                strokeWidth="8" fill="transparent" 
                strokeDasharray={`${2 * Math.PI * 40}`}
                strokeDashoffset={`${2 * Math.PI * 40 * (1 - successRate / 100)}`}
                strokeLinecap="round"
              />
            </svg>
            <div className="absolute text-center">
              <span className="text-2xl font-black text-white">{successRate}%</span>
              <span className="block text-[8px] uppercase tracking-wider font-bold text-slate-500">Aciertos</span>
            </div>
          </div>
          <span className="text-xs font-bold text-slate-400 uppercase tracking-widest">Rendimiento General</span>
        </div>

        {/* Answer ratios */}
        <div className="stat-card flex flex-col justify-between">
          <span className="text-xs font-extrabold text-slate-500 uppercase tracking-widest mb-4">Preguntas Respondidas</span>
          <div className="space-y-4">
            <div className="flex justify-between items-end">
              <div>
                <span className="block text-3xl font-black text-white">{totalAnswered}</span>
                <span className="text-[10px] text-slate-400 uppercase font-bold tracking-wider">Total</span>
              </div>
              <div className="text-right">
                <span className="block text-sm font-bold text-emerald-400">+{correct} aciertos</span>
                <span className="block text-sm font-bold text-red-400">-{wrong} fallos</span>
              </div>
            </div>
            {/* simple line progress */}
            <div className="progress-bar w-full">
              <div 
                className="progress-fill bg-emerald-500" 
                style={{ width: `${totalAnswered > 0 ? (correct / totalAnswered) * 100 : 0}%` }}
              />
            </div>
          </div>
        </div>

        {/* Best exam score */}
        <div className="stat-card flex flex-col justify-between">
          <span className="text-xs font-extrabold text-slate-500 uppercase tracking-widest mb-4">Modo Examen (Simulacros)</span>
          <div>
            <span className="block text-4xl font-black text-red-400 mb-1">{stats.bestExamScore}%</span>
            <span className="text-xs text-slate-400 block font-medium">Mejor calificación en simulacros</span>
            <div className="mt-4 flex items-center gap-1.5 text-xs text-slate-400">
              <span className="inline-block w-2.5 h-2.5 rounded-full bg-red-500/20 border border-red-500/30"></span>
              <span>{stats.examSessions} exámenes realizados</span>
            </div>
          </div>
        </div>

        {/* Activity tracking */}
        <div className="stat-card flex flex-col justify-between">
          <span className="text-xs font-extrabold text-slate-500 uppercase tracking-widest mb-4">Actividad Reciente</span>
          <div>
            <span className="text-lg font-black text-slate-200 block mb-1">Última Sesión</span>
            <span className="text-2xl font-extrabold text-indigo-400 block mb-3">{stats.lastSessionDate}</span>
            <span className="text-xs text-slate-400">Sigue entrenando de forma regular para mejorar tu retención a largo plazo.</span>
          </div>
        </div>

      </div>

      {/* Modality breakdown grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        
        {/* Reading breakdown */}
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-6 shadow-xl">
          <div className="flex items-center gap-3 mb-6">
            <div className="w-10 h-10 rounded-xl bg-indigo-600/20 text-indigo-400 flex items-center justify-center">
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
              </svg>
            </div>
            <div>
              <h3 className="font-extrabold text-white">Rendimiento en Reading</h3>
              <p className="text-xs text-slate-400">Comprensión de textos técnicos</p>
            </div>
            <span className="ml-auto text-xl font-black text-indigo-400">{readingRate}%</span>
          </div>

          <div className="space-y-4">
            <div className="flex justify-between text-xs text-slate-400">
              <span>{stats.readingCorrect} correctas</span>
              <span>{stats.readingWrong} incorrectas</span>
            </div>
            <div className="progress-bar w-full">
              <div 
                className="progress-fill bg-indigo-500" 
                style={{ width: `${readingRate}%` }}
              />
            </div>
            <p className="text-xs text-slate-500 leading-relaxed italic">
              * El reading evalúa tu capacidad para interpretar especificaciones técnicas y marcos de seguridad oficiales (ENS, Ley 39/2015, etc.).
            </p>
          </div>
        </div>

        {/* Listening breakdown */}
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-6 shadow-xl">
          <div className="flex items-center gap-3 mb-6">
            <div className="w-10 h-10 rounded-xl bg-pink-600/20 text-pink-400 flex items-center justify-center">
              <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
              </svg>
            </div>
            <div>
              <h3 className="font-extrabold text-white">Rendimiento en Listening</h3>
              <p className="text-xs text-slate-400">Locución y comprensión oral</p>
            </div>
            <span className="ml-auto text-xl font-black text-pink-400">{listeningRate}%</span>
          </div>

          <div className="space-y-4">
            <div className="flex justify-between text-xs text-slate-400">
              <span>{stats.listeningCorrect} correctas</span>
              <span>{stats.listeningWrong} incorrectas</span>
            </div>
            <div className="progress-bar w-full">
              <div 
                className="progress-fill bg-pink-500" 
                style={{ width: `${listeningRate}%` }}
              />
            </div>
            <p className="text-xs text-slate-500 leading-relaxed italic">
              * El listening utiliza la síntesis de voz. Entrenar el oído con acentos nativos mejora la capacidad de discernimiento durante el examen real.
            </p>
          </div>
        </div>

      </div>

      {/* Weak vocabulary lists */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-xl">
        <h3 className="text-lg font-extrabold text-slate-200 mb-2">Vocabulario más fallado</h3>
        <p className="text-xs text-slate-400 mb-6">
          Los términos clave de las preguntas que has fallado se añaden aquí automáticamente para ayudarte en el repaso. Responder correctamente a sus preguntas los eliminará de esta lista.
        </p>

        {stats.weakVocabulary.length === 0 ? (
          <div className="text-center py-8 bg-slate-950/40 rounded-2xl border border-slate-800 border-dashed text-slate-500 text-xs">
            🎉 ¡Excelente! No tienes palabras pendientes de repaso.
          </div>
        ) : (
          <div className="flex flex-wrap gap-2.5">
            {stats.weakVocabulary.map((item, idx) => (
              <span 
                key={idx} 
                className="inline-flex items-center gap-1.5 px-3 py-1.5 bg-slate-950/80 hover:bg-slate-950 border border-slate-800 rounded-xl text-xs text-slate-300 shadow-sm"
              >
                <span className="w-1.5 h-1.5 rounded-full bg-indigo-500"></span>
                {item}
              </span>
            ))}
          </div>
        )}
      </div>

    </div>
  );
};
