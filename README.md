# IT English Exam Trainer 🚀

**IT English Exam Trainer** es una aplicación web interactiva de alto rendimiento diseñada específicamente para opositores de los Cuerpos de Tecnologías de la Información y las Comunicaciones (TIC) de la Administración Pública del Estado (subgrupos A1, A2 y C1).

La aplicación permite practicar la comprensión lectora (**Reading**) y auditiva (**Listening**) de textos técnicos en inglés sobre informática, redes, seguridad, gobernanza, bases de datos y desarrollo de software, adaptándose a las condiciones oficiales de las convocatorias de oposición.

---

## ✨ Características Principales

1. **Práctica Temática (Reading & Listening)**:
   - Lectura de textos técnicos reales de exámenes.
   - Escucha interactiva con reproducción de voz personalizable a tres velocidades (lento, normal y rápido) utilizando la API de síntesis de voz del navegador (**Web Speech API**).
   - Vocabulario clave extraído por cada pregunta con su respectiva traducción al español y explicaciones detalladas.

2. **Tres Niveles de Dificultad**:
   - **Easy**: Textos cortos y vocabulario técnico general.
   - **Medium**: Artículos especializados y preguntas detalladas.
   - **Exam**: Textos reales y simulaciones idénticas a los exámenes de oposición oficial.

3. **Simulador de Examen Completo**:
   - Temporizador en tiempo real para medir la velocidad de respuesta.
   - Selección dinámica de preguntas (10, 20, 50 o **todas las preguntas de la base de datos**).
   - Generación aleatoria equilibrada de preguntas mezclando comprensión lectora y auditiva.
   - Revisión minuciosa post-examen con explicaciones de cada pregunta.

4. **Estadísticas de Entrenamiento**:
   - Cálculo del rendimiento general, desglose por Reading vs. Listening y récord del simulacro.
   - **Historial de Vocabulario más Fallado**: Genera automáticamente un glosario con los términos clave que has fallado en tus respuestas para ayudarte a enfocar tu estudio. Se actualiza atómicamente y las palabras se eliminan una vez que respondes correctamente la pregunta.
   - Guardado local de datos persistido mediante `localStorage` (sin necesidad de inicio de sesión o conexión a internet).

---

## 🛠️ Tecnologías Utilizadas

- **Framework**: React 19 + TypeScript + Vite
- **Estilos**: Tailwind CSS 4
- **Servicios**: Web Speech Synthesis API
- **Persistencia**: LocalStorage de HTML5

---

## 🚀 Instalación y Uso

### Requisitos Previos

Asegúrate de tener instalado [Node.js](https://nodejs.org/) (versión 18 o superior recomendada) y un gestor de paquetes como `npm`.

### 1. Clonar el repositorio e instalar dependencias

Accede al directorio del proyecto e instala los módulos de Node:

```bash
npm install
```

### 2. Ejecutar en desarrollo

Inicia el servidor de desarrollo local con recarga rápida de Vite:

```bash
npm run dev
```

Una vez que se inicie, abre en tu navegador la dirección que aparezca en consola (normalmente `http://localhost:5173/`).

### 3. Compilar para producción

Genera el empaquetado optimizado para producción en la carpeta `dist`:

```bash
npm run build
```

### 4. Vista previa de producción

Previsualiza localmente el build de producción generado:

```bash
npm run preview
```

---

## 📝 Cómo Añadir Nuevas Preguntas

La base de datos de preguntas está completamente tipada y centralizada en el archivo `src/data/questions.ts`.

Para añadir una nueva pregunta:

1. Abre el archivo [src/data/questions.ts](file:///home/hector/master-antigravity/eng_list_read/src/data/questions.ts).
2. Agrega un nuevo objeto al array `questions` siguiendo la interfaz de tipo `Question`:

### Formato de una Pregunta:

```typescript
{
  id: number;              // Identificador único (autoincrementado)
  type: 'reading' | 'listening'; // Tipo de ejercicio
  level: 'easy' | 'medium' | 'exam'; // Nivel de dificultad
  text: string;            // El texto técnico en inglés (se leerá mediante voz en Listening)
  question: string;        // La pregunta tipo test sobre el texto
  options: [string, string, string, string]; // Cuatro opciones de respuesta obligatorias
  correctAnswer: number;   // Índice de la respuesta correcta (0 para A, 1 para B, 2 para C, 3 para D)
  explanation: string;     // Explicación técnica de la respuesta correcta (en español)
  translation: string;     // Traducción completa del texto técnico (en español)
  vocabulary: [
    { word: string; translation: string },
    ...
  ]                        // Lista de términos clave de vocabulario técnico con traducción
}
```

### Ejemplo de nueva pregunta:

```typescript
  {
    id: 61,
    type: 'reading',
    level: 'easy',
    text: 'A firewall is a network security device that monitors and filters incoming and outgoing network traffic based on an organization\'s previously established security policies.',
    question: 'What is the primary function of a firewall?',
    options: [
      'To compile source code into machine code.',
      'To monitor and filter network traffic based on security policies.',
      'To perform periodic incremental backups of data.',
      'To resolve domain names to system IP addresses.'
    ],
    correctAnswer: 1,
    explanation: 'Un cortafuegos (firewall) es un dispositivo de seguridad de red cuyo propósito principal es monitorear y filtrar el tráfico de entrada y salida basándose en políticas de seguridad predefinidas.',
    translation: 'Un cortafuegos es un dispositivo de seguridad de red que monitorea y filtra el tráfico de red entrante y saliente basándose en políticas de seguridad previamente establecidas por una organización.',
    vocabulary: [
      { word: 'firewall', translation: 'cortafuegos' },
      { word: 'incoming traffic', translation: 'tráfico entrante' },
      { word: 'security policies', translation: 'políticas de seguridad' }
    ]
  }
```

Una vez que guardes el archivo `src/data/questions.ts`, la aplicación recargará automáticamente y la nueva pregunta estará disponible de inmediato en los modos de Práctica y en el Simulador de Examen de manera balanceada.
