# 🎓 EduAI Mentor – Multi-Agent GenAI Learning Assistant

EduAI Mentor is an intelligent **multi-agent education platform** built using **Google ADK + Gemini**, designed to provide personalized learning, smart exam planning, automated evaluation, and teacher support through agent orchestration.

This project was developed as part of a **GenAI Hackathon submission** with a strong focus on **agent intelligence separation**, **tool-based reasoning**, and **real-world EdTech impact**.

---

## 🚀 Key Features

### 👨‍🎓 Student-Facing Capabilities
- 📚 Concept explanations with adaptive teaching style
- 🧠 Diagnostic analysis of misconceptions
- 🗺️ Personalized learning roadmaps
- 📝 Smart exam preparation plans
- 🎯 Practice quizzes and flashcards
- 📄 PDF generation for study & exam plans
- 🌐 Automatic response language adaptation (user’s query language)

### 👩‍🏫 Teacher-Facing Capabilities
- 📝 Question paper generator
- 📊 Student diagnostic insights
- 📘 Homework & study plan creation
- 📄 Printable academic plans (PDF)

---

## 🧠 Multi-Agent Architecture

The system follows **intelligence separation**, ensuring scalability and explainability.

### 🎯 Core Agents

| Agent Name | Role |
|-----------|------|
| **Tutor Agent** | Explains concepts, answers doubts, adapts tone & language |
| **Diagnostic Agent** | Detects misconceptions, learning gaps, risk scores |
| **Study Buddy Agent** | Provides motivation, tips, and revision help |
| **Exam Planner Agent** | Generates structured exam preparation plans |
| **Quiz Agent** | Creates topic-wise quizzes |
| **Flashcard Agent** | Generates quick-revision flashcards |
| **Notes Summarizer Agent** | Summarizes long notes & PDFs |
| **Question Paper Generator** | Creates exam-ready question papers |
| **Language Preference Agent** | Detects and applies user language automatically |
| **Root Agent** | Orchestrates tools, syncs agents, formats final response |

---

## 🛠️ Tools Integrated

- `exam_planner`
- `study_buddy`
- `notes_summarizer`
- `flashcard_generator`
- `learning_roadmap`
- `quiz_agent`
- `diagnostic_agent`
- `tutor_agent`
- `question_paper_generator`
- `read_pdf_content`
- `generate_plan_pdf`
- `format_plan_for_print`
- `fetch_today_date`
- `language_preference_agent`

All agents are wrapped using **AgentTool** and invoked dynamically by the **Root Agent**.

---

## 🏗️ Tech Stack

- **Google ADK (Agent Development Kit)**
- **Gemini LLM**
- **Python**
- **dotenv**
- **Modular Agent + Tool Architecture**

---

## 📂 Project Structure

EduAI-Mentor/
│
├── agents/
│ ├── tutor_agent.py
│ ├── diagnostic_agent.py
│ ├── exam_planner.py
│ ├── quiz_agent.py
│ └── ...
│
├── tools_agents.py
├── root_agent.py
├── requirements.txt
├── .env
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone <repository-url>
cd EduAI-Mentor

2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Environment Variables

Create a .env file:

MODEL_NAME=gemini-1.5-flash

▶️ Run the Project
python main.py

🧪 Example Queries

“Explain Newton’s Laws in Hindi”

“Create a 7-day exam plan for Data Structures”

“Generate a question paper on Java OOPs”

“Why is force not mass × velocity?”

“Summarize this PDF and generate flashcards”

🏆 Why This Project Stands Out

✅ True agent intelligence separation
✅ Real-world EdTech use case
✅ Tool-calling + orchestration (not prompt-only)
✅ Multilingual, student-centric design
✅ PDF & print-ready outputs
✅ Scalable for schools, colleges, and coaching platforms

📌 Future Enhancements

Voice-based tutoring

Student progress memory (long-term)

Analytics dashboard

Classroom & batch management

Web UI integration

👨‍💻 Author

Akshay Kumar
Engineering Student | Full-Stack Developer | GenAI Enthusiast

📜 License

This project is submitted for hackathon evaluation and educational use.


---

If you want, I can also:
- ✨ Shorten this for **GitHub submission**
- 🧑‍⚖️ Rewrite it **specifically for judges**
- 🌐 Add **screenshots / diagrams**
- 📄 Create a **one-page project summary PDF**

Just tell me 👍