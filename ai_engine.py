
import os

from dotenv import load_dotenv
from google import genai


# ==========================================
# ENVIRONMENT CONFIGURATION
# ==========================================

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"


def get_api_key():

    # First check local environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    # Then check Streamlit Cloud secrets
    try:

        import streamlit as st

        api_key = st.secrets.get(
            "GEMINI_API_KEY",
            None
        )

        if api_key:
            return api_key

    except Exception:
        pass

    raise ValueError(
        "Gemini API key not configured. "
        "Add GEMINI_API_KEY to your .env file "
        "or Streamlit Cloud secrets."
    )


# ==========================================
# GEMINI CLIENT
# ==========================================

def create_client():

    api_key = get_api_key()

    return genai.Client(
        api_key=api_key
    )


# ==========================================
# PROMPT CONSTRUCTION
# ==========================================

def create_prompt(
    code,
    mode,
    error_message=""
):

    common_instruction = """
You are CodeFix AI, an intelligent Python programming assistant.

Follow these rules:

1. Give technically accurate answers.
2. Explain concepts in simple English.
3. Use clear headings and bullet points.
4. Provide corrected code when appropriate.
5. Do not invent errors that are not supported by the code.
6. Explain important changes.
7. If information is insufficient, clearly state that.
8. Never claim that code has been executed unless it actually has.
"""

    if mode == "Debug My Code":

        task = f"""
TASK: DEBUG MY CODE

User's error message:
{error_message}

Submitted Python code:
```python
{code}
```

Please provide:

1. Identified error.
2. Why the error occurs.
3. Exact location if identifiable.
4. Corrected Python code.
5. Explanation of the correction.
6. How to prevent this error in future.
"""

    elif mode == "Explain My Code":

        task = f"""
TASK: EXPLAIN MY CODE

Submitted Python code:
```python
{code}
```

Please provide:

1. Purpose of the program.
2. Explanation of important statements.
3. How the program works step by step.
4. Expected output, if it can be determined.
5. Important Python concepts used.
"""

    elif mode == "Improve My Code":

        task = f"""
TASK: IMPROVE MY CODE

Submitted Python code:
```python
{code}
```

Please provide:

1. Problems with the current implementation.
2. Improved Python code.
3. Explanation of improvements.
4. Readability and maintainability suggestions.
5. Any limitations or trade-offs.

Preserve the original intended functionality.
"""

    elif mode == "Generate Test Cases":

        task = f"""
TASK: GENERATE TEST CASES

Submitted Python code:
```python
{code}
```

Please provide:

1. Important test scenarios.
2. Normal input test cases.
3. Boundary test cases.
4. Invalid input test cases.
5. Expected results.
6. Python pytest test code.

Do not claim the generated tests have been executed.
"""

    else:

        raise ValueError("Unsupported AI tool selected.")

    return common_instruction + "\n\n" + task


# ==========================================
# GEMINI AI RESPONSE
# ==========================================

def get_ai_response(
    code,
    mode,
    error_message=""
):

    if not code or not code.strip():

        raise ValueError("Python code cannot be empty.")

    prompt = create_prompt(
        code=code,
        mode=mode,
        error_message=error_message
    )

    client = create_client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    result = response.text

    if not result:

        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return result
