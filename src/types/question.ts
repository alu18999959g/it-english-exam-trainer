export type QuestionType = 'reading' | 'listening';
export type Level = 'easy' | 'medium' | 'exam';
export type AppView = 'home' | 'reading' | 'listening' | 'exam' | 'stats';

export interface VocabularyItem {
  word: string;
  translation: string;
}

export interface Question {
  id: number;
  type: QuestionType;
  level: Level;
  text: string;
  question: string;
  options: string[];
  correctAnswer: number; // index of correct option
  explanation: string;
  vocabulary: VocabularyItem[];
  translation: string;
}

export interface Stats {
  totalAnswered: number;
  correctAnswers: number;
  wrongAnswers: number;
  readingCorrect: number;
  readingWrong: number;
  listeningCorrect: number;
  listeningWrong: number;
  examSessions: number;
  bestExamScore: number; // Percentage 0-100
  weakVocabulary: string[];
  lastSessionDate: string;
}
