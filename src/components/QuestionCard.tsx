import React, { useState, useEffect } from 'react';
import type { Question } from '../types/question';

interface QuestionCardProps {
  question: Question;
  onAnswer: (isCorrect: boolean) => void;
  onNext: () => void;
}

export const QuestionCard: React.FC<QuestionCardProps> = ({ question, onAnswer, onNext }) => {
  const [selectedOption, setSelectedOption] = useState<number | null>(null);
  const [isSubmitted, setIsSubmitted] = useState(false);

  // Reset state when question changes
  useEffect(() => {
    setSelectedOption(null);
    setIsSubmitted(false);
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
  };

  return (
    <div className="max-w-3xl mx-auto bg-slate-900/60 border border-slate-800 rounded-3xl p-6 md:p-8 shadow-2xl animate-slide-up">
      {/* Top badges */}
      <div className="flex justify-between items-center mb-6">
        <span className={`badge badge-${question.level}`}>
          Nivel {question.level}
        </span>
        <span className="badge badge-reading">
          Modo Reading
        </span>
      </div>

      {/* English Text Box */}
      <div className="bg-slate-950/80 border border-slate-800/80 rounded-2xl p-5 md:p-6 mb-6">
        <h4 className="text-xs uppercase font-extrabold tracking-widest text-slate-500 mb-3">
          Texto en inglés (Reading Passages)
        </h4>
        <p className="text-slate-100 text-base md:text-lg leading-relaxed font-serif">
          {question.text}
        </p>
      </div>

      {/* Question */}
      <div className="mb-6">
        <h3 className="text-lg md:text-xl font-bold text-white flex items-start gap-2">
          <span className="text-indigo-400">Q:</span>
          {question.question}
        </h3>
      </div>

      {/* Options list */}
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

      {/* Action buttons */}
      <div className="flex justify-end gap-3 mb-6">
        {!isSubmitted ? (
          <button
            onClick={handleSubmit}
            disabled={selectedOption === null}
            className="btn-primary py-2.5 px-6 disabled:opacity-40 disabled:pointer-events-none disabled:transform-none"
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

      {/* Detailed review (revealed after submission) */}
      {isSubmitted && (
        <div className="border-t border-slate-800 pt-6 mt-6 space-y-6 animate-fade-in">
          
          {/* Correction result alert */}
          <div className={`p-4 rounded-xl flex items-center gap-3 border ${
            selectedOption === question.correctAnswer
              ? 'bg-emerald-950/20 text-emerald-400 border-emerald-500/20'
              : 'bg-red-950/20 text-red-400 border-red-500/20'
          }`}>
            <span className="text-xl">
              {selectedOption === question.correctAnswer ? '✓ Correcto' : '✗ Incorrecto'}
            </span>
          </div>

          {/* Explanation */}
          <div>
            <h4 className="text-sm font-black text-slate-300 uppercase tracking-wider mb-2">
              Explicación (Español):
            </h4>
            <p className="text-slate-400 text-sm leading-relaxed">
              {question.explanation}
            </p>
          </div>

          {/* Translation of text */}
          <div className="bg-slate-950/40 rounded-xl p-4 border border-slate-800/60">
            <h4 className="text-sm font-black text-indigo-400 uppercase tracking-wider mb-2">
              Traducción del texto:
            </h4>
            <p className="text-slate-400 text-sm italic leading-relaxed">
              "{question.translation}"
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
                  <span className="font-bold text-indigo-300">{vocab.word}</span>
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
