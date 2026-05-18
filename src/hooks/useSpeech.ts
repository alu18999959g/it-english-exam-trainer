import { useState, useEffect, useRef } from 'react';

export type SpeechRate = 'slow' | 'normal' | 'fast';

export function useSpeech() {
  const [isPlaying, setIsPlaying] = useState(false);
  const [rate, setRate] = useState<SpeechRate>('normal');
  const utteranceRef = useRef<SpeechSynthesisUtterance | null>(null);

  const stop = () => {
    if (typeof window !== 'undefined' && window.speechSynthesis) {
      window.speechSynthesis.cancel();
      setIsPlaying(false);
    }
  };

  useEffect(() => {
    return () => {
      stop();
    };
  }, []);

  const speak = (text: string) => {
    if (typeof window === 'undefined' || !window.speechSynthesis) {
      alert('La Web Speech API no está soportada en este navegador.');
      return;
    }

    stop();

    // Small delay to ensure synthesis is cancelled before starting a new one
    setTimeout(() => {
      const utterance = new SpeechSynthesisUtterance(text);
      
      // Determine speech speed rate
      if (rate === 'slow') {
        utterance.rate = 0.75;
      } else if (rate === 'fast') {
        utterance.rate = 1.25;
      } else {
        utterance.rate = 1.0;
      }

      // Try to find a good English voice
      const voices = window.speechSynthesis.getVoices();
      const enVoice = voices.find(v => v.lang.startsWith('en-') && (v.name.includes('Google') || v.name.includes('Natural') || v.name.includes('Zira') || v.name.includes('David')));
      if (enVoice) {
        utterance.voice = enVoice;
      } else {
        // Fallback to any english voice
        const fallbackEn = voices.find(v => v.lang.startsWith('en'));
        if (fallbackEn) {
          utterance.voice = fallbackEn;
        }
      }

      utterance.onend = () => {
        setIsPlaying(false);
      };

      utterance.onerror = () => {
        setIsPlaying(false);
      };

      utteranceRef.current = utterance;
      setIsPlaying(true);
      window.speechSynthesis.speak(utterance);
    }, 50);
  };

  return {
    speak,
    stop,
    isPlaying,
    rate,
    setRate
  };
}
