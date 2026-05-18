import React, { useState, useEffect, useRef } from 'react';
import type { Question } from '../types/question';
import { useSpeech, type SpeechRate } from '../hooks/useSpeech';
import { pickRandom, formatTime } from '../utils/shuffle';

interface ExamModeProps {
  allQuestions: Question[];
  recordExamResult: (
    questions: Question[],
    answers: Record<number, number>,
    scorePercent: number
  ) => void;
}

type ExamState = 'setup' | 'running' | 'completed';

export const ExamMode: React.FC<ExamModeProps> = ({ allQuestions, recordExamResult }) => {
  const [examState, setExamState] = useState<ExamState>('setup');
  const [questionCount, setQuestionCount] = useState<number>(10);
  const [examQuestions, setExamQuestions] = useState<Question[]>([]);
  const [currentIdx, setCurrentIdx] = useState<number>(0);
  const [answers, setAnswers] = useState<Record<number, number>>({}); // questionId -> chosenOptionIndex
  
  // Timer state
  const [elapsedSeconds, setElapsedSeconds] = useState<number>(0);
  const timerRef = useRef<any | null>(null);

  // Speech support for listening questions in exam
  const { speak, stop, isPlaying, rate, setRate } = useSpeech();

  // Clean up timer on unmount
  useEffect(() => {
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
      stop();
    };
  }, []);

  // Control speech stop when current question index changes
  useEffect(() => {
    stop();
    // Auto speak if the exam is running and the current question is a listening question
    if (examState === 'running' && examQuestions[currentIdx]?.type === 'listening') {
      const timer = setTimeout(() => {
        speak(examQuestions[currentIdx].text);
      }, 500);
      return () => clearTimeout(timer);
    }
  }, [currentIdx, examState]);

  const startExam = () => {
    // Select N questions mixing reading and listening randomly
    const selected = pickRandom(allQuestions, questionCount);
    setExamQuestions(selected);
    setAnswers({});
    setCurrentIdx(0);
    setElapsedSeconds(0);
    setExamState('running');

    // Start timer
    if (timerRef.current) clearInterval(timerRef.current);
    timerRef.current = setInterval(() => {
      setElapsedSeconds(prev => prev + 1);
    }, 1000);
  };

  const selectAnswer = (optionIdx: number) => {
    const q = examQuestions[currentIdx];
    setAnswers(prev => ({
      ...prev,
      [q.id]: optionIdx
    }));
  };

  const handleNext = () => {
    if (currentIdx < examQuestions.length - 1) {
      setCurrentIdx(currentIdx + 1);
    }
  };

  const handlePrev = () => {
    if (currentIdx > 0) {
      setCurrentIdx(currentIdx - 1);
    }
  };

  const finishExam = () => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }
    stop();
    setExamState('completed');

    // Calculate final scores
    let correct = 0;
    examQuestions.forEach(q => {
      const chosen = answers[q.id];
      const isCorrect = chosen === q.correctAnswer;
      if (isCorrect) correct++;
    });

    const percent = Math.round((correct / examQuestions.length) * 100);
    
    // Save the entire session atomically
    recordExamResult(examQuestions, answers, percent);
  };

  const resetExamSetup = () => {
    setExamState('setup');
    setExamQuestions([]);
    setAnswers({});
    setCurrentIdx(0);
    setElapsedSeconds(0);
  };

  // 1. SETUP SCREEN
  if (examState === 'setup') {
    return (
      <div className="max-w-xl mx-auto bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-2xl animate-fade-in text-center">
        <div className="w-16 h-16 rounded-full bg-red-600/10 text-red-400 flex items-center justify-center mx-auto mb-6">
          <svg className="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
          </svg>
        </div>
        <h3 className="text-2xl font-extrabold text-white mb-2">Simulador de Examen</h3>
        <p className="text-slate-400 text-sm mb-6 max-w-sm mx-auto leading-relaxed">
          Pon a prueba tus conocimientos técnicos en condiciones reales de examen. El simulacro incluye una mezcla equilibrada de Reading y Listening.
        </p>

        {/* Question count selector */}
        <div className="mb-8">
          <span className="block text-xs font-extrabold text-slate-500 uppercase tracking-widest mb-3">
            Selecciona el número de preguntas:
          </span>
          <div className="grid grid-cols-4 gap-3 max-w-sm mx-auto">
            {[10, 20, 50].map(count => (
              <button
                key={count}
                onClick={() => setQuestionCount(count)}
                className={`py-3 rounded-xl text-sm font-bold border transition-all ${
                  questionCount === count
                    ? 'bg-red-600 text-white border-red-500 shadow-md shadow-red-950/30'
                    : 'bg-slate-900 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                {count}
              </button>
            ))}
            <button
              onClick={() => setQuestionCount(allQuestions.length)}
              className={`py-3 px-1 rounded-xl text-xs font-bold border transition-all ${
                questionCount === allQuestions.length
                  ? 'bg-red-600 text-white border-red-500 shadow-md shadow-red-950/30'
                  : 'bg-slate-900 border-slate-800 text-slate-400 hover:border-slate-700'
              }`}
            >
              Todas ({allQuestions.length})
            </button>
          </div>
        </div>

        {/* Alert and disclaimer */}
        <div className="bg-slate-950/60 rounded-2xl p-4 border border-slate-800 text-left text-xs text-slate-400 leading-relaxed mb-8">
          <ul className="list-disc list-inside space-y-1.5">
            <li>Las correcciones no se muestran de inmediato.</li>
            <li>Se mezclarán lecturas con fragmentos orales (síntesis de voz).</li>
            <li>Un temporizador registrará tu velocidad de respuesta.</li>
          </ul>
        </div>

        <button onClick={startExam} className="btn-primary w-full bg-gradient-to-r from-red-600 to-rose-600 shadow-red-900/30">
          Comenzar Simulacro Oficial
        </button>
      </div>
    );
  }

  // 2. ACTIVE EXAM RUNNING
  if (examState === 'running') {
    const activeQuestion = examQuestions[currentIdx];

    return (
      <div className="max-w-3xl mx-auto space-y-6 animate-fade-in">
        
        {/* Top Control Bar with timer */}
        <div className="flex justify-between items-center bg-slate-900/80 border border-slate-800 px-4 py-3 rounded-2xl sticky top-20 z-40 backdrop-blur">
          <div className="flex items-center gap-2">
            <span className="text-xs font-bold text-slate-400">Progreso:</span>
            <span className="text-sm font-black text-white">
              {currentIdx + 1} de {examQuestions.length}
            </span>
          </div>
          <div className="flex items-center gap-3">
            <div className="flex items-center gap-1.5 px-3 py-1 bg-red-600/10 border border-red-500/20 text-red-400 text-sm font-bold rounded-full">
              <svg className="w-4 h-4 animate-spin-slow" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <span>{formatTime(elapsedSeconds)}</span>
            </div>
            <button
              onClick={() => {
                if (window.confirm('¿Seguro que deseas finalizar el examen ahora? Las preguntas sin responder contarán como fallos.')) {
                  finishExam();
                }
              }}
              className="px-3.5 py-1.5 bg-red-600 hover:bg-red-500 text-white rounded-xl text-xs font-bold transition-all shadow shadow-red-900/20"
            >
              Finalizar
            </button>
          </div>
        </div>

        {/* Progress bar */}
        <div className="progress-bar w-full">
          <div 
            className="progress-fill bg-red-500" 
            style={{ width: `${((currentIdx + 1) / examQuestions.length) * 100}%` }}
          />
        </div>

        {/* Question Details container */}
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-2xl relative">
          
          <div className="flex justify-between items-center mb-6">
            <span className={`badge badge-${activeQuestion.level}`}>
              {activeQuestion.level}
            </span>
            <span className={`badge badge-${activeQuestion.type}`}>
              {activeQuestion.type === 'reading' ? '📖 Reading' : '🎧 Listening'}
            </span>
          </div>

          {/* Reading type question */}
          {activeQuestion.type === 'reading' ? (
            <div className="bg-slate-950/80 border border-slate-800/80 rounded-2xl p-5 md:p-6 mb-6">
              <h4 className="text-xs uppercase font-extrabold tracking-widest text-slate-500 mb-3">
                Texto en inglés (Reading Passage)
              </h4>
              <p className="text-slate-100 text-base md:text-lg leading-relaxed font-serif">
                {activeQuestion.text}
              </p>
            </div>
          ) : (
            // Listening type question audio controller (No text revealed during exam)
            <div className="bg-slate-950/80 border border-slate-800 rounded-2xl p-6 mb-6 flex flex-col items-center justify-center text-center">
              <div className="relative mb-3 flex items-center justify-center">
                <div className={`w-12 h-12 rounded-full bg-pink-600/20 flex items-center justify-center text-pink-400 z-10 ${isPlaying ? 'animate-pulse' : ''}`}>
                  <svg className="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
                  </svg>
                </div>
                {isPlaying && <div className="absolute inset-0 rounded-full bg-pink-500/10 animate-ping"></div>}
              </div>
              
              <div className="flex gap-2 mb-4">
                <button
                  onClick={() => speak(activeQuestion.text)}
                  className="px-4 py-2 bg-pink-600 hover:bg-pink-500 text-white rounded-lg font-bold text-xs shadow flex items-center gap-1.5"
                >
                  {isPlaying ? 'Volver a Escuchar' : 'Reproducir Audio'}
                </button>
                {isPlaying && (
                  <button onClick={stop} className="px-3 py-2 bg-slate-800 text-slate-300 rounded-lg text-xs font-bold border border-slate-700">
                    Detener
                  </button>
                )}
              </div>

              {/* Speech rate controller */}
              <div className="flex items-center gap-2">
                <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500">Velocidad:</span>
                <div className="flex bg-slate-900 p-0.5 rounded-lg border border-slate-800">
                  {(['slow', 'normal', 'fast'] as SpeechRate[]).map(r => (
                    <button
                      key={r}
                      onClick={() => {
                        setRate(r);
                        if (isPlaying) speak(activeQuestion.text);
                      }}
                      className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                        rate === r ? 'bg-pink-600 text-white' : 'text-slate-400 hover:text-slate-200'
                      }`}
                    >
                      {r === 'slow' ? 'Lento' : r === 'fast' ? 'Rápido' : 'Normal'}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Question */}
          <div className="mb-6">
            <h3 className="text-lg md:text-xl font-bold text-white flex items-start gap-2">
              <span className="text-red-400">Q:</span>
              {activeQuestion.question}
            </h3>
          </div>

          {/* Options */}
          <div className="space-y-3 mb-8">
            {activeQuestion.options.map((option, idx) => {
              const isSelected = answers[activeQuestion.id] === idx;
              return (
                <button
                  key={idx}
                  onClick={() => selectAnswer(idx)}
                  className={`option-btn ${isSelected ? 'selected-neutral' : ''}`}
                >
                  <div className="flex items-center gap-3">
                    <span className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold border transition-colors ${
                      isSelected 
                        ? 'bg-blue-600 border-blue-400 text-white' 
                        : 'border-slate-700 text-slate-400 bg-slate-900/60'
                    }`}>
                      {String.fromCharCode(65 + idx)}
                    </span>
                    <span className="flex-1">{option}</span>
                  </div>
                </button>
              );
            })}
          </div>

          {/* Navigation keys inside exam */}
          <div className="flex justify-between border-t border-slate-800 pt-6 mt-6">
            <button
              onClick={handlePrev}
              disabled={currentIdx === 0}
              className="btn-secondary py-2 px-4 text-sm disabled:opacity-30 disabled:pointer-events-none"
            >
              &larr; Anterior
            </button>

            {currentIdx < examQuestions.length - 1 ? (
              <button
                onClick={handleNext}
                className="btn-primary py-2 px-6 text-sm bg-gradient-to-r from-blue-600 to-indigo-600"
              >
                Siguiente &rarr;
              </button>
            ) : (
              <button
                onClick={finishExam}
                className="btn-primary py-2 px-6 text-sm bg-gradient-to-r from-red-600 to-rose-600 shadow-red-900/20"
              >
                Finalizar Examen
              </button>
            )}
          </div>

        </div>
      </div>
    );
  }

  // 3. EXAM RESULTS & REVIEW SCREEN
  if (examState === 'completed') {
    let totalCorrect = 0;
    examQuestions.forEach(q => {
      if (answers[q.id] === q.correctAnswer) totalCorrect++;
    });
    
    const percentage = Math.round((totalCorrect / examQuestions.length) * 100);

    return (
      <div className="max-w-4xl mx-auto space-y-8 animate-fade-in">
        
        {/* Results Banner card */}
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-2xl text-center">
          <span className="text-xs uppercase font-extrabold tracking-widest text-slate-500 mb-2 block">
            Resultado del simulacro
          </span>
          <h2 className="text-4xl md:text-5xl font-black text-white mb-6">
            {percentage >= 50 ? '🎉 ¡Examen Aprobado!' : '⚠️ Necesitas Practicar Más'}
          </h2>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 max-w-2xl mx-auto mb-8">
            <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
              <span className="block text-3xl font-black text-blue-400">{percentage}%</span>
              <span className="text-[10px] uppercase font-bold text-slate-500 tracking-wider">Nota final</span>
            </div>
            <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
              <span className="block text-3xl font-black text-emerald-400">{totalCorrect}</span>
              <span className="text-[10px] uppercase font-bold text-slate-500 tracking-wider">Aciertos</span>
            </div>
            <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
              <span className="block text-3xl font-black text-red-400">{examQuestions.length - totalCorrect}</span>
              <span className="text-[10px] uppercase font-bold text-slate-500 tracking-wider">Fallos</span>
            </div>
            <div className="bg-slate-950 p-4 rounded-2xl border border-slate-800">
              <span className="block text-3xl font-black text-amber-400">{formatTime(elapsedSeconds)}</span>
              <span className="text-[10px] uppercase font-bold text-slate-500 tracking-wider">Tiempo</span>
            </div>
          </div>

          <div className="flex flex-col sm:flex-row justify-center gap-3">
            <button onClick={startExam} className="btn-primary px-6 bg-gradient-to-r from-red-600 to-rose-600 shadow-red-900/30">
              Repetir Simulacro
            </button>
            <button onClick={resetExamSetup} className="btn-secondary px-6">
              Salir al Menú
            </button>
          </div>
        </div>

        {/* Detailed Question By Question Review */}
        <div className="space-y-6">
          <h3 className="text-xl font-bold text-slate-200">Revisión detallada de preguntas</h3>
          {examQuestions.map((q, idx) => {
            const chosenOption = answers[q.id];
            const isCorrect = chosenOption === q.correctAnswer;

            return (
              <div 
                key={q.id} 
                className={`bg-slate-900/40 border rounded-3xl p-6 md:p-8 space-y-4 transition-colors ${
                  isCorrect ? 'border-emerald-500/20 bg-emerald-950/5' : 'border-red-500/20 bg-red-950/5'
                }`}
              >
                {/* Header Badge */}
                <div className="flex flex-wrap justify-between items-center gap-2">
                  <div className="flex items-center gap-2">
                    <span className={`w-7 h-7 rounded-full flex items-center justify-center text-xs font-black text-white ${
                      isCorrect ? 'bg-emerald-600' : 'bg-red-600'
                    }`}>
                      {idx + 1}
                    </span>
                    <span className="text-sm font-bold text-slate-300">
                      Pregunta #{q.id}
                    </span>
                  </div>
                  <div className="flex gap-2">
                    <span className={`badge badge-${q.level}`}>{q.level}</span>
                    <span className={`badge badge-${q.type}`}>{q.type}</span>
                  </div>
                </div>

                {/* English Text */}
                <div className="bg-slate-950/70 border border-slate-800 p-4 rounded-xl">
                  <span className="block text-[10px] uppercase font-bold text-slate-500 tracking-wider mb-1.5">Texto en inglés:</span>
                  <p className="text-slate-100 text-sm leading-relaxed font-serif">{q.text}</p>
                </div>

                {/* Translation */}
                <div className="bg-slate-950/30 border border-slate-800/50 p-4 rounded-xl">
                  <span className="block text-[10px] uppercase font-bold text-indigo-400 tracking-wider mb-1.5">Traducción al español:</span>
                  <p className="text-slate-400 text-sm italic leading-relaxed">"{q.translation}"</p>
                </div>

                {/* Question */}
                <h4 className="font-bold text-white text-base mt-2">
                  Q: {q.question}
                </h4>

                {/* Option chosen indicator */}
                <div className="space-y-2">
                  {q.options.map((option, optIdx) => {
                    let optClass = "border-slate-800 bg-slate-950/30 text-slate-400";
                    if (optIdx === q.correctAnswer) {
                      optClass = "border-emerald-500/40 bg-emerald-950/20 text-emerald-400 font-semibold";
                    } else if (optIdx === chosenOption) {
                      optClass = "border-red-500/40 bg-red-950/20 text-red-400 font-semibold";
                    }

                    return (
                      <div key={optIdx} className={`border p-3 rounded-xl text-xs flex items-center gap-2 ${optClass}`}>
                        <span className={`w-5 h-5 rounded-full flex items-center justify-center text-[10px] font-bold border ${
                          optIdx === q.correctAnswer 
                            ? 'bg-emerald-600 border-emerald-400 text-white' 
                            : optIdx === chosenOption 
                              ? 'bg-red-600 border-red-400 text-white' 
                              : 'border-slate-700 bg-slate-900'
                        }`}>
                          {String.fromCharCode(65 + optIdx)}
                        </span>
                        <span>{option}</span>
                        {optIdx === q.correctAnswer && <span className="ml-auto text-[10px] bg-emerald-500/10 text-emerald-400 px-2 py-0.5 rounded-full">Respuesta Correcta</span>}
                        {optIdx === chosenOption && optIdx !== q.correctAnswer && <span className="ml-auto text-[10px] bg-red-500/10 text-red-400 px-2 py-0.5 rounded-full">Tu Respuesta</span>}
                      </div>
                    );
                  })}
                </div>

                {/* Explanation */}
                <div className="pt-2">
                  <span className="block text-[10px] uppercase font-bold text-slate-500 tracking-wider mb-1">Explicación:</span>
                  <p className="text-slate-400 text-xs leading-relaxed">{q.explanation}</p>
                </div>

                {/* Vocabulary */}
                <div className="pt-2">
                  <span className="block text-[10px] uppercase font-bold text-slate-500 tracking-wider mb-2">Vocabulario clave:</span>
                  <div className="flex flex-wrap gap-2">
                    {q.vocabulary.map((v, vIdx) => (
                      <span key={vIdx} className="bg-slate-950/60 border border-slate-800 text-[10px] px-2.5 py-1 rounded-lg">
                        <span className="font-bold text-indigo-300">{v.word}</span>
                        <span className="text-slate-500 mx-1">&rarr;</span>
                        <span className="text-slate-400">{v.translation}</span>
                      </span>
                    ))}
                  </div>
                </div>

              </div>
            );
          })}
        </div>

      </div>
    );
  }

  return null;
};
