# 🎓 AI Lecture Study Assistant

An AI-powered web application that transforms lecture audio and video into transcripts, organized study notes, important topics, and interactive quizzes. It helps students revise lecture content and prepare for examinations more efficiently.

## ✨ Features

- **Lecture Upload:** Upload audio and video files in MP3, WAV, M4A, and MP4 formats.
- **Speech-to-Text:** Convert lecture audio into text using Faster-Whisper.
- **AI Topic Extraction:** Identify main topics, subtopics, important concepts, and keywords.
- **AI Study Notes:** Generate topic-wise explanations, definitions, examples, summaries, and key takeaways.
- **Quiz Generation:** Create multiple-choice questions from lecture content.
- **Ask AI:** Ask questions about the uploaded lecture and receive explanations based on its transcript.
- **Transcript Download:** Download the generated transcript.
- **Study Materials:** Download generated study notes and quizzes.
- **Study Dashboard:** View transcript word count, extracted topics, quiz questions, and study-note status.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Faster-Whisper | Speech-to-text conversion |
| Google Gemini API | AI-powered content generation |
| MongoDB | Database integration |
| Mutagen | Audio/video metadata |
| Python-dotenv | Environment variable management |

## 📁 Project Structure

```text
AI-Lecture-Study-Assistant/
│
├── app.py
├── assets/
│   └── styles.css
│
├── config/
│   └── settings.py
│
├── modules/
│   ├── ai_processor.py
│   ├── database.py
│   ├── embeddings.py
│   ├── flashcard_generator.py
│   ├── preprocessing.py
│   ├── quiz_generator.py
│   ├── rag_pipeline.py
│   ├── speech_to_text.py
│   ├── summarizer.py
│   └── topic_extractor.py
│
├── ui/
│   ├── components.py
│   └── styles.py
│
├── utils/
│   ├── file_handler.py
│   ├── helpers.py
│   └── text_utils.py
│
├── data/
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vignitha1/AI-Lecture-Study-Assistant.git
```

### 2. Navigate to the project directory

```bash
cd AI-Lecture-Study-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root and add your configuration:

```env
LLM_API_KEY=your_api_key_here
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=ai_lecture_assistant
```

Replace the placeholder API key with your actual API key. Keep your `.env` file private.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How to Use

1. Start the application.
2. Upload a lecture audio or video file.
3. Generate a transcript using speech recognition.
4. Extract important topics from the transcript.
5. Generate AI-powered study notes.
6. Create and attempt an interactive quiz.
7. Ask questions about the lecture.
8. Download your study materials.

## 🔐 Security

- API keys and credentials are stored in environment variables.
- Sensitive configuration files are excluded using `.gitignore`.
- Do not upload your `.env` file or private API keys to GitHub.

## 🎯 Project Objective

The objective of this project is to make lecture-based learning more effective by combining speech recognition and generative AI to convert recorded lectures into structured and interactive study resources.

## 👩‍💻 Author

**Vignitha Katthulwar**

GitHub: [@vignitha1](https://github.com/vignitha1)

---

⭐ If you find this project useful, consider giving the repository a star!
