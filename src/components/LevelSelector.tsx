import React from 'react';
import type { Level } from '../types/question';

interface LevelSelectorProps {
  selectedLevel: Level;
  onChange: (level: Level) => void;
}

export const LevelSelector: React.FC<LevelSelectorProps> = ({ selectedLevel, onChange }) => {
  const levels: { value: Level; label: string; desc: string; color: string; hoverColor: string; activeBg: string }[] = [
    {
      value: 'easy',
      label: 'Fácil (Easy)',
      desc: 'Conceptos y vocabulario IT básico e intermedio.',
      color: 'border-emerald-500/20 text-emerald-400 bg-emerald-950/20',
      hoverColor: 'hover:border-emerald-500/50 hover:bg-emerald-950/30',
      activeBg: 'bg-emerald-600 text-white shadow-lg shadow-emerald-900/30 border-emerald-500'
    },
    {
      value: 'medium',
      label: 'Medio (Medium)',
      desc: 'Vocabulario IT avanzado y administración pública.',
      color: 'border-amber-500/20 text-amber-400 bg-amber-950/20',
      hoverColor: 'hover:border-amber-500/50 hover:bg-amber-950/30',
      activeBg: 'bg-amber-600 text-white shadow-lg shadow-amber-900/30 border-amber-500'
    },
    {
      value: 'exam',
      label: 'Examen (Exam)',
      desc: 'Textos de nivel real de oposiciones oficiales del Estado.',
      color: 'border-red-500/20 text-red-400 bg-red-950/20',
      hoverColor: 'hover:border-red-500/50 hover:bg-red-950/30',
      activeBg: 'bg-red-600 text-white shadow-lg shadow-red-900/30 border-red-500'
    }
  ];

  return (
    <div className="flex flex-col md:flex-row gap-4 max-w-3xl mx-auto my-6 justify-center">
      {levels.map(level => {
        const isActive = selectedLevel === level.value;
        return (
          <div
            key={level.value}
            onClick={() => onChange(level.value)}
            className={`flex-1 flex flex-col items-center text-center p-4 rounded-2xl border-2 cursor-pointer transition-all duration-300 ${
              isActive 
                ? level.activeBg 
                : `border-slate-800 bg-slate-900/40 text-slate-300 ${level.hoverColor}`
            }`}
          >
            <span className="text-base font-bold mb-1">{level.label}</span>
            <span className={`text-[10px] uppercase font-bold tracking-widest px-2 py-0.5 rounded-full mb-2 ${
              isActive 
                ? 'bg-white/20 text-white' 
                : level.color
            }`}>
              Nivel {level.value}
            </span>
            <p className={`text-xs ${isActive ? 'text-white/80' : 'text-slate-400'}`}>
              {level.desc}
            </p>
          </div>
        );
      })}
    </div>
  );
};
