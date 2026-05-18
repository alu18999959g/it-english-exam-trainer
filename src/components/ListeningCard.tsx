import React, { useState, useEffect } from 'react';
import type { Question } from '../types/question';
import { useSpeech, type SpeechRate } from '../hooks/useSpeech';

interface ListeningCardProps {
  question: Question;
  onAnswer: (isCorrect: boolean) => void;
  onNext: () => void;
}

export const ListeningCard: React.FC<ListeningCardProps> = ({ question, onAnswer, onNext }) => {
  const { speak, stop, isPlaying, rate, setRate } = useSpeech();
  const [selectedOption, setSelectedOption] = useState<number | null>(null);
  const [isSubmitted, setIsSubmitted] = useState(false);

  // Automatically play audio when the question loads
  useEffect(() => {
    setSelectedOption(null);
    setIsSubmitted(false);
    
    // Play short delay to allow voices to load
    const timer = setTimeout(() => {
      speak(question.text);
    }, 400);

    return () => {
      clearTimeout(timer);
      stop();
    };
  }, [question]);

  const handleSelect = (idx: number) => {
    if (isSubmitted) return;
    setSelectedOption(idx);
  };

  const handleSubmit = () => {
    if (selectedOption === null || isSubmitted) return;
    setIsSubmitted(true);
    const isCorrect = selectedOption === question.correctAnswer;
    onAnswer(isCorrect);
    stop(); // stop speech on submission
  };

  const handleRateChange = (newRate: SpeechRate) => {
    setRate(newRate);
    // If it was playing, replay at new rate
    if (isPlaying) {
      speak(question.text);
    }
  };

  return (
    <div className="max-w-3xl mx-auto bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-2xl animate-slide-up">
      {/* Badges */}
      <div className="flex justify-between items-center mb-6">
        <span className={`badge badge-${question.level}`}>
          Nivel {question.level}
        </span>
        <span className="badge badge-listening">
          Modo Listening
        </span>
      </div>

      {/* Audio Controls Panel */}
      <div className="bg-slate-950/80 border border-slate-800 rounded-2xl p-6 mb-6 flex flex-col items-center justify-center text-center">
        
        {/* Animated Sound Wave or Audio Icon */}
        <div className="relative mb-4 flex items-center justify-center">
          <div className={`w-16 h-16 rounded-full bg-pink-600/20 flex items-center justify-center text-pink-400 z-10 ${
            isPlaying ? 'animate-pulse' : ''
          }`}>
            <svg className="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              {isPlaying ? (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
              ) : (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
              )}
            </svg>
          </div>
          {isPlaying && (
            <>
              <div className="absolute inset-0 rounded-full bg-pink-500/10 animate-ping"></div>
              <div className="absolute -inset-2 rounded-full bg-pink-500/5 animate-pulse"></div>
            </>
          )}
        </div>

        {/* Audio Button controls */}
        <div className="flex flex-wrap justify-center gap-3 mb-6">
          <button
            onClick={() => speak(question.text)}
            className="px-5 py-2.5 bg-pink-600 hover:bg-pink-500 text-white rounded-xl font-bold text-sm shadow-lg shadow-pink-900/30 flex items-center gap-2 transition-all hover:-translate-y-0.5"
          >
            <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z" />
            </svg>
            {isPlaying ? 'Reproducir de nuevo' : 'Reproducir Audio'}
          </button>
          
          {isPlaying && (
            <button
              onClick={stop}
              className="px-5 py-2.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-xl font-bold text-sm border border-slate-700 flex items-center gap-2 transition-all"
            >
              <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 10a1 1 0 011-1h4a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 01-1-1v-4z" />
              </svg>
              Detener
            </button>
          )}
        </div>

        {/* Speed rate selection */}
        <div className="w-full max-w-xs border-t border-slate-800 pt-4">
          <span className="block text-xs font-bold text-slate-500 uppercase tracking-widest mb-2.5">
            Velocidad de locución
          </span>
          <div className="flex bg-slate-900 p-1 rounded-xl border border-slate-800/80">
            {(['slow', 'normal', 'fast'] as SpeechRate[]).map(r => {
              const label = r === 'slow' ? 'Lento' : r === 'fast' ? 'Rápido' : 'Normal';
              return (
                <button
                  key={r}
                  onClick={() => handleRateChange(r)}
                  className={`flex-1 py-1 rounded-lg text-xs font-bold transition-all ${
                    rate === r
                      ? 'bg-pink-600/20 text-pink-400 border border-pink-500/30 shadow-sm'
                      : 'text-slate-400 hover:text-slate-200'
                  }`}
                >
                  {label}
                </button>
              );
            })}
          </div>
        </div>

      </div>

      {/* Question */}
      <div className="mb-6">
        <h3 className="text-lg md:text-xl font-bold text-white flex items-start gap-2">
          <span className="text-pink-400">Q:</span>
          {question.question}
        </h3>
        <p className="text-xs text-slate-400 mt-1 italic">
          (Puedes responder sin necesidad de leer el texto)
        </p>
      </div>

      {/* Options */}
      <div className="space-y-3 mb-8">
        {question.options.map((option, idx) => {
          let btnClass = "";
          if (isSubmitted) {
            if (idx === question.correctAnswer) {
              btnClass = "correct";
            } else if (idx === selectedOption) {
              btnClass = "wrong";
            } else {
              btnClass = "opacity-50 pointer-events-none";
            }
          } else {
            if (idx === selectedOption) {
              btnClass = "selected-neutral";
            }
          }

          return (
            <button
              key={idx}
              disabled={isSubmitted}
              onClick={() => handleSelect(idx)}
              className={`option-btn ${btnClass}`}
            >
              <div className="flex items-center gap-3">
                <span className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold border transition-colors ${
                  selectedOption === idx 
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

      {/* Confirmation & Next Buttons */}
      <div className="flex justify-end gap-3 mb-6">
        {!isSubmitted ? (
          <button
            onClick={handleSubmit}
            disabled={selectedOption === null}
            className="btn-primary py-2.5 px-6 disabled:opacity-40 disabled:pointer-events-none"
          >
            Confirmar Respuesta
          </button>
        ) : (
          <button
            onClick={onNext}
            className="btn-primary py-2.5 px-6 bg-gradient-to-r from-emerald-600 to-teal-600 shadow-emerald-900/30 hover:shadow-emerald-950/40"
          >
            Siguiente Pregunta &rarr;
          </button>
        )}
      </div>

      {/* Reveal answers, translation and vocabulary on submission */}
      {isSubmitted && (
        <div className="border-t border-slate-800 pt-6 mt-6 space-y-6 animate-fade-in">
          
          {/* Result Alert */}
          <div className={`p-4 rounded-xl flex items-center gap-3 border ${
            selectedOption === question.correctAnswer
              ? 'bg-emerald-950/20 text-emerald-400 border-emerald-500/20'
              : 'bg-red-950/20 text-red-400 border-red-500/20'
          }`}>
            <span className="text-xl">
              {selectedOption === question.correctAnswer ? '✓ Correcto' : '✗ Incorrecto'}
            </span>
          </div>

          {/* Original english text (now visible) */}
          <div className="bg-slate-950/80 border border-slate-800 rounded-xl p-4">
            <h4 className="text-sm font-black text-pink-400 uppercase tracking-wider mb-2">
              Texto Original en Inglés:
            </h4>
            <p className="text-slate-100 text-base leading-relaxed font-serif">
              {question.text}
            </p>
          </div>

          {/* Translation of text */}
          <div className="bg-slate-950/40 rounded-xl p-4 border border-slate-800/60">
            <h4 className="text-sm font-black text-slate-300 uppercase tracking-wider mb-2">
              Traducción (Español):
            </h4>
            <p className="text-slate-400 text-sm italic leading-relaxed">
              "{question.translation}"
            </p>
          </div>

          {/* Explanation */}
          <div>
            <h4 className="text-sm font-black text-slate-300 uppercase tracking-wider mb-2">
              Explicación:
            </h4>
            <p className="text-slate-400 text-sm leading-relaxed">
              {question.explanation}
            </p>
          </div>

          {/* Vocabulary */}
          <div>
            <h4 className="text-sm font-black text-slate-300 uppercase tracking-wider mb-3">
              Vocabulario Clave:
            </h4>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
              {question.vocabulary.map((vocab, idx) => (
                <div key={idx} className="flex justify-between items-center bg-slate-950/60 border border-slate-800 p-2.5 rounded-lg text-xs">
                  <span className="font-bold text-pink-300">{vocab.word}</span>
                  <span className="text-slate-400">{vocab.translation}</span>
                </div>
              ))}
            </div>
          </div>

        </div>
      )}
    </div>
  );
};
