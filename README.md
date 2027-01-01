# 🔧 CodeFix AI – Intelligent Programming Assistant

An AI-powered programming assistant that helps developers debug, understand, improve and test Python code.

## 🚀 Features

- **Debug My Code:** Identify errors, understand their causes and get corrected code.
- **Explain My Code:** Understand Python programs through beginner-friendly explanations.
- **Improve My Code:** Improve code readability and maintainability.
- **Generate Test Cases:** Generate test cases for different scenarios.
- **Static Code Analysis:** Detect potential issues using Pyflakes.
- **Input Validation:** Validate code before AI analysis.
- **AI Integration:** Generate programming assistance using Google Gemini.
- **Download Reports:** Download AI analysis results.

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- Pyflakes
- Pytest

## 🏗️ Project Architecture

```text
User
 |
 v
Streamlit Interface
 |
 v
Input Validation
 |
 v
Python Static Analysis
 |
 v
Gemini AI Engine
 |
 v
AI Analysis Results
 |
 v
Download Report
```

## 📂 Project Structure

```text
CodeFix-AI/
├── app.py
├── validators.py
├── ai_engine.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_validators.py
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL]
```

2. Navigate into the project:

```bash
cd CodeFix-AI
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file:

```text
GEMINI_API_KEY=your_gemini_api_key
```

7. Start the application:

```bash
streamlit run app.py
```

## 🧪 Run Tests

```bash
python -m pytest -v
```

## 🔐 Security

- API keys are stored in environment variables.
- Private credentials should never be committed to GitHub.
- User code is submitted to the configured Gemini API for analysis.

## 📌 Current Limitations

- Currently supports Python only.
- AI-generated corrections require developer review.
- Static analysis cannot identify every runtime error.
- Generated test cases should be executed and verified.

## 👩‍💻 Author

**Sheela Gowthami**

B.Tech Computer Science and Engineering Student

GitHub: https://github.com/sheelagowthami

LinkedIn: [Your LinkedIn Profile]

---

Built as a Generative AI and software engineering portfolio project.
