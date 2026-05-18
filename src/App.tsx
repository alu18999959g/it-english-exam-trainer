import React, { useState, useEffect } from 'react';
import type { AppView, Level, Question } from './types/question';
import { questions } from './data/questions';
import { useStats } from './hooks/useStats';
import { Header } from './components/Header';
import { Home } from './components/Home';
import { LevelSelector } from './components/LevelSelector';
import { QuestionCard } from './components/QuestionCard';
import { ListeningCard } from './components/ListeningCard';
import { ExamMode } from './components/ExamMode';
import { StatsPanel } from './components/StatsPanel';
import { shuffle } from './utils/shuffle';

export const App: React.FC = () => {
  const [view, setView] = useState<AppView>('home');
  const [level, setLevel] = useState<Level>('easy');
  const [practiceQuestions, setPracticeQuestions] = useState<Question[]>([]);
  const [practiceIdx, setPracticeIdx] = useState<number>(0);

  const { stats, recordAnswer, recordExamResult, resetStats } = useStats();

  // Handle building practice questions based on view (reading/listening) and level selection
  useEffect(() => {
    if (view === 'reading' || view === 'listening') {
      const filtered = questions.filter(
        q => q.type === view && q.level === level
      );
      // Shuffle the list for a better learning flow
      setPracticeQuestions(shuffle(filtered));
      setPracticeIdx(0);
    }
  }, [view, level]);

  const handleNextPractice = () => {
    if (practiceIdx < practiceQuestions.length - 1) {
      setPracticeIdx(prev => prev + 1);
    } else {
      // Loop over or reshuffle when done
      const filtered = questions.filter(
        q => q.type === (view as any) && q.level === level
      );
      setPracticeQuestions(shuffle(filtered));
      setPracticeIdx(0);
    }
  };

  const handleAnswerPractice = (isCorrect: boolean) => {
    const activeQ = practiceQuestions[practiceIdx];
    if (activeQ) {
      recordAnswer(activeQ, isCorrect);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col selection:bg-blue-600 selection:text-white">
      {/* Header navigation bar */}
      <Header currentView={view} setView={setView} />

      {/* Main Container */}
      <main className="flex-1 w-full max-w-6xl mx-auto px-4 py-8">
        
        {/* VIEW 1: HOME SCREEN */}
        {view === 'home' && (
          <Home setView={setView} stats={stats} />
        )}

        {/* VIEW 2: READING PRACTICE */}
        {view === 'reading' && (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-black text-white">Práctica de Lectura (Reading)</h2>
              <p className="text-sm text-slate-400">Selecciona el nivel e interpreta el texto técnico en inglés.</p>
            </div>
            
            <LevelSelector selectedLevel={level} onChange={setLevel} />

            {practiceQuestions.length > 0 ? (
              <div className="space-y-4">
                <div className="max-w-3xl mx-auto flex justify-between items-center px-4 text-xs font-bold text-slate-500">
                  <span>Pregunta {practiceIdx + 1} de {practiceQuestions.length}</span>
                  <span className="uppercase tracking-widest text-indigo-400">Lecturas de nivel {level}</span>
                </div>
                <QuestionCard
                  key={practiceQuestions[practiceIdx].id}
                  question={practiceQuestions[practiceIdx]}
                  onAnswer={handleAnswerPractice}
                  onNext={handleNextPractice}
                />
              </div>
            ) : (
              <div className="text-center py-12 text-slate-500">
                Cargando preguntas de lectura...
              </div>
            )}
          </div>
        )}

        {/* VIEW 3: LISTENING PRACTICE */}
        {view === 'listening' && (
          <div className="space-y-6">
            <div className="text-center">
              <h2 className="text-2xl font-black text-white">Práctica de Escucha (Listening)</h2>
              <p className="text-sm text-slate-400">Escucha la locución técnica y responde a las preguntas tipo test.</p>
            </div>

            <LevelSelector selectedLevel={level} onChange={setLevel} />

            {practiceQuestions.length > 0 ? (
              <div className="space-y-4">
                <div className="max-w-3xl mx-auto flex justify-between items-center px-4 text-xs font-bold text-slate-500">
                  <span>Pregunta {practiceIdx + 1} de {practiceQuestions.length}</span>
                  <span className="uppercase tracking-widest text-pink-400">Locuciones de nivel {level}</span>
                </div>
                <ListeningCard
                  key={practiceQuestions[practiceIdx].id}
                  question={practiceQuestions[practiceIdx]}
                  onAnswer={handleAnswerPractice}
                  onNext={handleNextPractice}
                />
              </div>
            ) : (
              <div className="text-center py-12 text-slate-500">
                Cargando preguntas de escucha...
              </div>
            )}
          </div>
        )}

        {/* VIEW 4: EXAM SIMULATOR */}
        {view === 'exam' && (
          <ExamMode
            allQuestions={questions}
            recordExamResult={recordExamResult}
          />
        )}

        {/* VIEW 5: STATS PANEL */}
        {view === 'stats' && (
          <StatsPanel stats={stats} resetStats={resetStats} />
        )}

      </main>

      {/* Footer */}
      <footer className="border-t border-slate-900 bg-slate-950 py-6 text-center text-xs text-slate-500">
        <p>IT English Exam Trainer &copy; 2026. Diseñado para opositores de informática del Estado.</p>
      </footer>
    </div>
  );
};
export default App;
