import os
import re
import json
import random
import google.generativeai as genai

# Setup Gemini API configurations
# Load .env file manually if it exists to populate os.environ
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
if os.path.exists(env_path):
    try:
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    os.environ[key.strip()] = val.strip()
    except Exception as e:
        print(f"[EduGenie] Warning: Failed to parse .env file: {e}")

api_key = os.environ.get("GEMINI_API_KEY")
has_api = False

if api_key:
    try:
        genai.configure(api_key=api_key)
        has_api = True
        print("[EduGenie] Gemini API successfully configured. Live LLM mode active.")
    except Exception as e:
        print(f"[EduGenie] Warning: Failed to configure Gemini API: {e}. Falling back to mock responses.")
else:
    print("[EduGenie] No GEMINI_API_KEY environment variable found. Falling back to mock responses.")

def clean_json_text(text: str) -> str:
    """
    Cleans markdown formatting ticks (e.g. ```json ... ```) from a text response.
    """
    # Remove markdown code block symbols if they wrap the JSON
    text = re.sub(r"^```(?:json)?\n", "", text, flags=re.MULTILINE)
    text = re.sub(r"\n```$", "", text, flags=re.MULTILINE)
    return text.strip()


def answer_question(question: str) -> str:
    """
    Answers educational questions. Uses Gemini if active; else falls back to mock logic.
    """
    q_lower = question.lower().strip()
    if not q_lower:
        return "Please ask a valid educational question."

    if has_api:
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = (
                "You are EduGenie, a friendly and experienced educational AI assistant. "
                "Answer the following question in a clear, concise, structured, and informative way. "
                "Format your answer using clean markdown. Use bold headings, list items, or code snippets "
                "where it helps readability. Question:\n" + question
            )
            response = model.generate_content(prompt)
            if response and response.text:
                return response.text.strip()
        except Exception as e:
            print(f"[EduGenie API Error] in answer_question: {e}. Using mock fallback.")

    # MOCK FALLBACK DATA
    if "ocean" in q_lower:
        return (
            "The **Pacific Ocean** is the largest and deepest of Earth's oceanic divisions. "
            "It extends from the Arctic Ocean in the north to the Southern Ocean in the south "
            "and is bounded by Asia and Australia in the west and the Americas in the east. "
            "It covers about 46% of Earth's water surface and about 32% of its total surface area, "
            "making it larger than all of Earth's land area combined."
        )
    if "sql" in q_lower:
        return (
            "**SQL (Structured Query Language)** is a standardized programming language used to manage "
            "relational databases and perform various operations on the data in them. "
            "Initially developed in the 1970s, it is widely used today by developers and data analysts "
            "to query, update, insert, and delete records, as well as schema creation and database administration."
        )
    if "python" in q_lower:
        return (
            "**Python** is a high-level, general-purpose, interpreted programming language. "
            "Its design philosophy emphasizes code readability through the use of significant indentation. "
            "Python is dynamically-typed and garbage-collected. It supports multiple programming paradigms, "
            "including structured, object-oriented, and functional programming. "
            "It is highly popular for Web Development, Data Science, and Artificial Intelligence."
        )
    if "photosynthesis" in q_lower:
        return (
            "**Photosynthesis** is the process used by plants, algae, and certain bacteria to harness "
            "energy from sunlight and turn it into chemical energy. The chemical equation is:\n\n"
            "`6CO₂ + 6H₂O + Light Energy → C₆H₁₂O₆ + 6O₂`\n\n"
            "This process takes place inside the **chloroplasts** of plant cells, specifically utilizing "
            "**chlorophyll**, the green pigment that absorbs light."
        )
    if "gravity" in q_lower:
        return (
            "**Gravity** (or gravitation) is a natural phenomenon by which all things with mass or energy "
            "are brought toward one another. On Earth, gravity gives weight to physical objects, and the Moon's "
            "gravity causes the ocean tides. Sir Isaac Newton first formulated the mathematical law of "
            "universal gravitation in 1687, which was later refined by Albert Einstein in his theory of General Relativity."
        )

    return (
        f"That is an interesting question! **\"{question}\"** falls under educational research. \n\n"
        "Here is a general breakdown of how you can study this concept:\n"
        "1. **Core Definition:** Identify the primary terms and what subject area it belongs to (e.g. Science, Tech, History).\n"
        "2. **Key Elements:** Research the primary components, equations, or structures that drive this concept.\n"
        "3. **Practical Application:** Look into real-world examples where this concept is applied in practice.\n\n"
        "*(Note: EduGenie is currently offline/unable to connect to its live LLM API. The above is a placeholder response.)*"
    )


def generate_quiz(topic: str, num_questions: int = 3) -> list:
    """
    Generates multiple-choice questions for a given topic. Uses Gemini if active; else falls back to mock.
    """
    topic_lower = topic.lower().strip()
    num_questions = max(1, min(num_questions, 10))

    if has_api:
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = (
                f"Generate a list of exactly {num_questions} multiple choice questions about the topic '{topic}'. "
                "Return your response as a valid JSON array. Each object in the array must contain exactly these keys: "
                "'question' (string), 'options' (list of exactly 4 strings), 'answer' (string matching one of options), "
                "and 'explanation' (string). Return ONLY raw JSON text. Do not write text before or after the JSON."
            )
            response = model.generate_content(prompt)
            if response and response.text:
                cleaned = clean_json_text(response.text)
                questions = json.loads(cleaned)
                
                # Check list format and append index id
                if isinstance(questions, list):
                    final_qs = []
                    for idx, q in enumerate(questions):
                        # Ensure fields are present
                        if all(k in q for k in ('question', 'options', 'answer', 'explanation')):
                            opts = list(q['options'])
                            # Shuffle options to make it random, keeping answer reference
                            if q['answer'] in opts:
                                random.shuffle(opts)
                                q['options'] = opts
                                q['id'] = idx + 1
                                final_qs.append(q)
                    if len(final_qs) > 0:
                        return final_qs
        except Exception as e:
            print(f"[EduGenie API Error] in generate_quiz: {e}. Using mock fallback.")

    # MOCK FALLBACK DATA
    quiz_db = {
        "sql": [
            {
                "question": "What does SQL stand for?",
                "options": ["Structured Query Language", "Simple Query Line", "Sequential Query Language", "Structured Question Language"],
                "answer": "Structured Query Language",
                "explanation": "SQL stands for Structured Query Language. It is used to communicate with databases."
            },
            {
                "question": "Which SQL statement is used to extract data from a database?",
                "options": ["GET", "SELECT", "EXTRACT", "OPEN"],
                "answer": "SELECT",
                "explanation": "The SELECT statement is used to query and pull data out of database tables."
            },
            {
                "question": "Which clause is used to filter records based on a condition?",
                "options": ["WHERE", "GROUP BY", "HAVING", "ORDER BY"],
                "answer": "WHERE",
                "explanation": "The WHERE clause is used to filter records, allowing only those that fulfill a specific condition to be returned."
            }
        ],
        "python": [
            {
                "question": "Which of the following is the correct file extension for Python files?",
                "options": [".pt", ".pyt", ".py", ".pyw"],
                "answer": ".py",
                "explanation": ".py is the standard file extension used for Python scripts."
            },
            {
                "question": "How do you start a single-line comment in Python?",
                "options": ["//", "#", "/*", "<!--"],
                "answer": "#",
                "explanation": "The hash (#) character is used to denote comments that span a single line in Python."
            }
        ]
    }

    matched_questions = []
    for k, v in quiz_db.items():
        if k in topic_lower:
            matched_questions = v.copy()
            break
            
    if not matched_questions:
        # Generic trivia fallback
        matched_questions = [
            {
                "question": f"Which of the following is a core concept of {topic.title()}?",
                "options": ["Fundamental definition and initial theory", "Superficial styling and decoration", "Unrelated external dependencies", "None of the above"],
                "answer": "Fundamental definition and initial theory",
                "explanation": f"When starting with {topic.title()}, establishing fundamental concepts is crucial for long-term learning."
            },
            {
                "question": f"Why is studying {topic.title()} beneficial?",
                "options": ["It has no practical applications", "It builds analytical thinking and domain-specific knowledge", "It is a passing fad with no future relevance", "It is strictly required"],
                "answer": "It builds analytical thinking and domain-specific knowledge",
                "explanation": f"{topic.title()} provides valuable insights that enhance intellectual development."
            }
        ]

    random.shuffle(matched_questions)
    selected = matched_questions[:num_questions]
    for idx, q in enumerate(selected):
        opts = q["options"].copy()
        random.shuffle(opts)
        q["options"] = opts
        q["id"] = idx + 1
        
    return selected


def summarize_text(text: str) -> dict:
    """
    Summarizes educational text. Uses Gemini if active; else falls back to mock logic.
    """
    text_clean = text.strip()
    word_count = len(text_clean.split())
    
    if word_count < 15:
        return {
            "summary": "The input text is too short to generate a meaningful summary.",
            "bullets": ["Please provide a text segment of at least 15-20 words."],
            "original_count": word_count,
            "summary_count": 0,
            "reduction": "0%"
        }

    if has_api:
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = (
                "Summarize the following educational text. Return your response as a valid JSON object. "
                "The object must contain exactly these keys: 'summary' (a 1-2 sentence TL;DR or overview) "
                "and 'bullets' (a list of 3-4 key bullet points summarizing the main details). "
                "Return ONLY raw JSON text. Text to summarize:\n" + text
            )
            response = model.generate_content(prompt)
            if response and response.text:
                cleaned = clean_json_text(response.text)
                summary_data = json.loads(cleaned)
                
                if isinstance(summary_data, dict) and 'summary' in summary_data and 'bullets' in summary_data:
                    summary_text = summary_data['summary'] + " " + " ".join(summary_data['bullets'])
                    summary_word_count = len(summary_text.split())
                    reduction_pct = max(0, round(((word_count - summary_word_count) / word_count) * 100))
                    
                    return {
                        "summary": summary_data['summary'],
                        "bullets": summary_data['bullets'],
                        "original_count": word_count,
                        "summary_count": summary_word_count,
                        "reduction": f"{reduction_pct}%"
                    }
        except Exception as e:
            print(f"[EduGenie API Error] in summarize_text: {e}. Using mock fallback.")

    # MOCK FALLBACK
    sentences = re.split(r'(?<=[.!?])\s+', text_clean)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    tldr = sentences[0]
    if len(sentences) > 1 and len(tldr.split()) < 10:
        tldr += " " + sentences[1]
        
    bullets = []
    if len(sentences) > 2:
        step = max(1, len(sentences) // 3)
        for i in range(1, len(sentences), step):
            if len(bullets) < 3 and sentences[i] not in bullets and sentences[i] != tldr:
                bullets.append(sentences[i])
    else:
        bullets = sentences[1:] if len(sentences) > 1 else [sentences[0]]
        
    if not bullets:
        bullets = ["Focuses on the primary themes introduced in the opening sentences."]
        
    bullets = [b if b.endswith('.') or b.endswith('!') or b.endswith('?') else b + '.' for b in bullets]
    
    summary_text = tldr + " " + " ".join(bullets)
    summary_word_count = len(summary_text.split())
    reduction_pct = max(0, round(((word_count - summary_word_count) / word_count) * 100))
    
    return {
        "summary": tldr,
        "bullets": bullets,
        "original_count": word_count,
        "summary_count": summary_word_count,
        "reduction": f"{reduction_pct}%"
    }


def generate_learning_path(topic: str) -> dict:
    """
    Generates a structured learning path with Beginner, Intermediate, and Advanced stages.
    """
    topic_lower = topic.lower().strip()
    
    if has_api:
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = (
                f"Generate a structured learning roadmap for the topic '{topic}'. "
                "Return your response as a valid JSON object. The object must contain exactly these keys: "
                "'topic' (string, normalized name of the topic), "
                "'beginner' (list of exactly 3 items, each containing 'title' and 'desc' keys for beginner concepts), "
                "'intermediate' (list of exactly 3 items, each containing 'title' and 'desc' keys for intermediate concepts), "
                "and 'advanced' (list of exactly 3 items, each containing 'title' and 'desc' keys for advanced concepts). "
                "Return ONLY raw JSON text."
            )
            response = model.generate_content(prompt)
            if response and response.text:
                cleaned = clean_json_text(response.text)
                path_data = json.loads(cleaned)
                
                # Verify structure
                if isinstance(path_data, dict) and all(k in path_data for k in ('topic', 'beginner', 'intermediate', 'advanced')):
                    return path_data
        except Exception as e:
            print(f"[EduGenie API Error] in generate_learning_path: {e}. Using mock fallback.")

    # MOCK FALLBACK DATA
    paths_db = {
        "sql": {
            "topic": "SQL (Structured Query Language)",
            "beginner": [
                {"title": "SQL Basics & Relational Concepts", "desc": "Understand tables, rows, columns, primary/foreign keys, and basic database design."},
                {"title": "Basic Queries (SELECT & FROM)", "desc": "Learn how to query data from a table, select specific columns, and rename columns using aliases."},
                {"title": "Filtering Data (WHERE)", "desc": "Master filtering rows with logical operators (=, !=, <, >, LIKE, IN, BETWEEN, AND, OR)."}
            ],
            "intermediate": [
                {"title": "Aggregations & Grouping", "desc": "Use COUNT, SUM, AVG, MIN, MAX with GROUP BY and HAVING clauses to summarize data."},
                {"title": "Table Joins (INNER, LEFT, RIGHT)", "desc": "Combine data from multiple tables using relationship keys and understand join types."},
                {"title": "Subqueries & CTEs", "desc": "Write nested queries and Common Table Expressions (WITH clause) to structure complex operations."}
            ],
            "advanced": [
                {"title": "Window Functions", "desc": "Perform analytics calculations across sets of rows using ROW_NUMBER, RANK, DENSE_RANK, and SUM() OVER."},
                {"title": "Indexing & Performance Tuning", "desc": "Learn how database indexing works, analyze query execution plans (EXPLAIN), and optimize slow queries."},
                {"title": "Stored Procedures & Triggers", "desc": "Write server-side functions, handle transactions (COMMIT, ROLLBACK), and automate workflows with triggers."}
            ]
        },
        "python": {
            "topic": "Python Programming",
            "beginner": [
                {"title": "Syntax & Variable Types", "desc": "Learn Python syntax, indentation rules, variables, and primitive types (int, float, str, bool)."},
                {"title": "Control Flow & Loops", "desc": "Understand conditionals (if-elif-else) and loops (for, while) to control program logic."},
                {"title": "Basic Data Structures", "desc": "Master working with built-in collections: Lists, Tuples, Dictionaries, and Sets."}
            ],
            "intermediate": [
                {"title": "Functions & Modules", "desc": "Write reusable code block functions, handle scopes, and import standard/external libraries."},
                {"title": "Object-Oriented Programming (OOP)", "desc": "Understand classes, objects, inheritance, polymorphism, and encapsulation in Python."},
                {"title": "File I/O & Exception Handling", "desc": "Learn to read/write files (txt, csv, json) and safely catch errors using try-except blocks."}
            ],
            "advanced": [
                {"title": "Decorators & Generators", "desc": "Optimize performance using custom decorators for meta-programming and generators for memory efficiency."},
                {"title": "Asynchronous Programming (Asyncio)", "desc": "Understand concurrent code execution, coroutines, and async web requests."},
                {"title": "Testing & Deployment", "desc": "Write unit tests using unittest or pytest, configure virtual environments, and package scripts for production."}
            ]
        }
    }

    for key, path in paths_db.items():
        if key in topic_lower:
            return path
            
    title_topic = topic.title().strip()
    return {
        "topic": title_topic,
        "beginner": [
            {"title": f"Introduction to {title_topic}", "desc": f"Learn the foundational history, core concepts, and key terminology of {title_topic}."},
            {"title": "Essential Setup & Basic Tools", "desc": "Configure your learning workspace, install necessary software, and run simple initial tests."},
            {"title": "Core Rules & Syntax", "desc": "Understand the main principles, constraints, and standard formulas that govern this field."}
        ],
        "intermediate": [
            {"title": "Practical Application Exercises", "desc": f"Apply basic rules to solve standard problems. Work on small, guided exercises for {title_topic}."},
            {"title": "Core Tools & Extensions", "desc": "Explore additional libraries, frameworks, or auxiliary methods to expand your capabilities."},
            {"title": "Common Troubleshooting", "desc": "Learn how to spot frequent errors, debug structural flaws, and read standard documentation."}
        ],
        "advanced": [
            {"title": "Complex Systems Integration", "desc": f"Combine multiple facets of {title_topic} to build comprehensive, non-trivial outputs or projects."},
            {"title": "Performance Optimization", "desc": "Measure efficiency, eliminate redundant steps, and apply advanced industry-standard best practices."},
            {"title": "Expert Projects & Mentorship", "desc": "Build an independent portfolio, solve open-ended problems, and learn to teach these topics to beginners."}
        ]
    }
