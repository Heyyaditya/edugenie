# EduGenie - Flask AI Educational Assistant

EduGenie is a lightweight, responsive, and modern AI-powered educational assistant designed to simplify and enhance learning. Built using **Python Flask**, **HTML5**, **CSS3**, and **Vanilla JavaScript** (without any frontend frameworks like React, Tailwind, or Bootstrap), it features a premium glassmorphic dark-slate layout and clean responsive interactions.

---

## Key Features

1. **Intelligent Question Answering (Ask AI):** Get fast answers to educational questions (science, geography, database code, etc.).
2. **Concept Explainer:** Synthesize complex definitions and terms into clear, simple paragraphs.
3. **Quiz Generator:** Create and self-grade multiple choice tests (Python, SQL, geography, etc.) with automated explanation reveals.
4. **Text Summarizer:** Condense long educational paragraphs down to key takeaways and check statistics like word-count reduction percentages.
5. **Learning Roadmap:** Chart step-by-step visual timelines (for SQL, Python, JavaScript, etc.) from Beginner to Advanced.

---

## Folder Structure

```text
EduGenie/
│
├── app.py                  # Main Flask entrypoint containing GET & POST route handlers
├── requirements.txt        # Python dependency specifications
├── README.md               # Project documentation & run guide
│
├── templates/              # HTML Base Templates
│   ├── layout.html         # Base master layout containing sticky header and footer
│   ├── index.html          # Hero section and features dashboard
│   ├── chat.html           # Question answering and concept explaining interface
│   ├── quiz.html           # MCQs generation and grading interface
│   ├── summarize.html      # Text summarizer input with dynamic character counter
│   ├── roadmap.html        # Interactive vertical timeline output
│   └── about.html          # Project summary and technology details
│
├── static/                 # Static Assets
│   ├── css/
│   │   └── style.css       # CSS style layout (dark theme, glassmorphism, responsive grids)
│   ├── js/
│   │   └── script.js       # Vanilla JS (AJAX Fetch handlers, validation, quiz grading)
│   └── images/             # Visual assets folder
│
└── utils/
    └── ai.py               # AI Service helpers with structured rule-based mock logic
```

---

## Setup & Run Instructions

Ensure Python 3 is installed on your computer.

### 1. Clone or copy files
Navigate into the project workspace directory:
```bash
cd EduGenie
```

### 2. Install Dependencies
Run the command below to install Python requirements:
```bash
pip install -r requirements.txt
```

### 3. Launch the Server
Execute the Flask server:
```bash
python app.py
```

Open your browser and navigate to:
**[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## API Decoupling: Hooking up Real AI

EduGenie is structured so that the frontend interacts with Flask endpoints entirely through asynchronous JSON `fetch` requests. This decouples user interactions from the actual AI processing engine.

To replace the mock logic with a live LLM (such as Google Gemini, OpenAI, or Anthropic):
1. Import your preferred library (e.g. `google-generativeai`) inside `utils/ai.py`.
2. Configure your API credentials.
3. Update the functions inside `utils/ai.py` (e.g. `answer_question(question)`) to query the API and return the response in the expected format (strings, lists, or dictionary keys).
4. No changes are required in `static/js/script.js` or the HTML template files.
