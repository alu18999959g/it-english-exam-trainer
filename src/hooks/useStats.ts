import { useState, useEffect } from 'react';
import type { Stats, Question } from '../types/question';

const DEFAULT_STATS: Stats = {
  totalAnswered: 0,
  correctAnswers: 0,
  wrongAnswers: 0,
  readingCorrect: 0,
  readingWrong: 0,
  listeningCorrect: 0,
  listeningWrong: 0,
  examSessions: 0,
  bestExamScore: 0,
  weakVocabulary: [],
  lastSessionDate: '-'
};

const LOCAL_STORAGE_KEY = 'it_english_exam_trainer_stats';

export function useStats() {
  const [stats, setStats] = useState<Stats>(DEFAULT_STATS);

  useEffect(() => {
    const stored = localStorage.getItem(LOCAL_STORAGE_KEY);
    if (stored) {
      try {
        setStats(JSON.parse(stored));
      } catch (e) {
        console.error('Error parsing stats from localStorage', e);
        setStats(DEFAULT_STATS);
      }
    }
  }, []);

  const saveStats = (newStats: Stats) => {
    setStats(newStats);
    localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(newStats));
  };

  const recordAnswer = (question: Question, isCorrect: boolean) => {
    const today = new Date().toLocaleDateString('es-ES');
    
    setStats(prevStats => {
      // Manage weak vocabulary list
      let updatedWeakVocab = [...prevStats.weakVocabulary];
      if (!isCorrect) {
        question.vocabulary.forEach(v => {
          const itemStr = `${v.word} (${v.translation})`;
          if (!updatedWeakVocab.includes(itemStr)) {
            updatedWeakVocab.push(itemStr);
          }
        });
        // Limit to 25 items to avoid clogging
        if (updatedWeakVocab.length > 25) {
          updatedWeakVocab = updatedWeakVocab.slice(-25);
        }
      } else {
        // If correct, remove vocabulary items from weak if they were there (gives positive reinforcement)
        question.vocabulary.forEach(v => {
          const itemStr = `${v.word} (${v.translation})`;
          updatedWeakVocab = updatedWeakVocab.filter(item => item !== itemStr);
        });
      }

      const newStats: Stats = {
        ...prevStats,
        totalAnswered: prevStats.totalAnswered + 1,
        correctAnswers: prevStats.correctAnswers + (isCorrect ? 1 : 0),
        wrongAnswers: prevStats.wrongAnswers + (isCorrect ? 0 : 1),
        readingCorrect: prevStats.readingCorrect + (question.type === 'reading' && isCorrect ? 1 : 0),
        readingWrong: prevStats.readingWrong + (question.type === 'reading' && !isCorrect ? 1 : 0),
        listeningCorrect: prevStats.listeningCorrect + (question.type === 'listening' && isCorrect ? 1 : 0),
        listeningWrong: prevStats.listeningWrong + (question.type === 'listening' && !isCorrect ? 1 : 0),
        weakVocabulary: updatedWeakVocab,
        lastSessionDate: today
      };

      localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(newStats));
      return newStats;
    });
  };

  const recordExamSession = (scorePercent: number) => {
    const today = new Date().toLocaleDateString('es-ES');
    setStats(prevStats => {
      const newStats: Stats = {
        ...prevStats,
        examSessions: prevStats.examSessions + 1,
        bestExamScore: Math.max(prevStats.bestExamScore, scorePercent),
        lastSessionDate: today
      };
      localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(newStats));
      return newStats;
    });
  };

  const recordExamResult = (
    questions: Question[],
    answers: Record<number, number>,
    scorePercent: number
  ) => {
    const today = new Date().toLocaleDateString('es-ES');
    
    setStats(prevStats => {
      let updatedWeakVocab = [...prevStats.weakVocabulary];
      
      let additionalTotal = 0;
      let additionalCorrect = 0;
      let additionalWrong = 0;
      let additionalReadingCorrect = 0;
      let additionalReadingWrong = 0;
      let additionalListeningCorrect = 0;
      let additionalListeningWrong = 0;

      questions.forEach(q => {
        const chosen = answers[q.id];
        const isCorrect = chosen === q.correctAnswer;
        
        additionalTotal++;
        if (isCorrect) {
          additionalCorrect++;
          if (q.type === 'reading') additionalReadingCorrect++;
          else additionalListeningCorrect++;
          
          // Remove vocab if correct
          q.vocabulary.forEach(v => {
            const itemStr = `${v.word} (${v.translation})`;
            updatedWeakVocab = updatedWeakVocab.filter(item => item !== itemStr);
          });
        } else {
          additionalWrong++;
          if (q.type === 'reading') additionalReadingWrong++;
          else additionalListeningWrong++;
          
          // Add vocab if wrong
          q.vocabulary.forEach(v => {
            const itemStr = `${v.word} (${v.translation})`;
            if (!updatedWeakVocab.includes(itemStr)) {
              updatedWeakVocab.push(itemStr);
            }
          });
        }
      });

      // Limit weak vocab to 25 items
      if (updatedWeakVocab.length > 25) {
        updatedWeakVocab = updatedWeakVocab.slice(-25);
      }

      const newStats: Stats = {
        totalAnswered: prevStats.totalAnswered + additionalTotal,
        correctAnswers: prevStats.correctAnswers + additionalCorrect,
        wrongAnswers: prevStats.wrongAnswers + additionalWrong,
        readingCorrect: prevStats.readingCorrect + additionalReadingCorrect,
        readingWrong: prevStats.readingWrong + additionalReadingWrong,
        listeningCorrect: prevStats.listeningCorrect + additionalListeningCorrect,
        listeningWrong: prevStats.listeningWrong + additionalListeningWrong,
        examSessions: prevStats.examSessions + 1,
        bestExamScore: Math.max(prevStats.bestExamScore, scorePercent),
        weakVocabulary: updatedWeakVocab,
        lastSessionDate: today
      };

      localStorage.setItem(LOCAL_STORAGE_KEY, JSON.stringify(newStats));
      return newStats;
    });
  };

  const resetStats = () => {
    saveStats(DEFAULT_STATS);
  };

  return {
    stats,
    recordAnswer,
    recordExamSession,
    recordExamResult,
    resetStats
  };
}
