
import streamlit as st

from validators import validate_input, analyze_python_code
from ai_engine import get_ai_response


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CodeFix AI",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #A78BFA;
}

.subtitle {
    font-size: 16px;
    color: #A0A0A0;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    min-height: 45px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    background: #191E29;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #303747;
}

textarea {
    font-family: monospace !important;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🔧 CodeFix AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your Intelligent Programming Assistant'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    "Debug, understand, improve and test your "
    "Python code with Generative AI."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.markdown("## 🔧 CodeFix AI")
st.sidebar.caption("AI-powered coding workspace")

mode = st.sidebar.radio(
    "Choose your AI tool",
    [
        "Debug My Code",
        "Explain My Code",
        "Improve My Code",
        "Generate Test Cases"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Supported Languages")
st.sidebar.success("Python")

st.sidebar.caption(
    "More programming languages may be added "
    "in future versions."
)

st.sidebar.divider()

st.sidebar.markdown("### Technology Stack")
st.sidebar.caption(
    "Python | Streamlit | Gemini AI | Pyflakes"
)


# ==========================================
# DASHBOARD
# ==========================================

st.subheader("Welcome to your coding workspace")

st.write(
    "Select a tool, enter your Python code "
    "and receive AI-powered assistance."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Tools", "4")

with col2:
    st.metric("Supported Languages", "1")

with col3:
    st.metric("Automated Tests", "10")


st.divider()


# ==========================================
# TOOL DESCRIPTION
# ==========================================

descriptions = {
    "Debug My Code":
        "Find programming errors and understand how to fix them.",

    "Explain My Code":
        "Understand your Python programs through simple explanations.",

    "Improve My Code":
        "Improve readability, structure and maintainability.",

    "Generate Test Cases":
        "Generate useful test cases for different scenarios."
}

st.subheader(mode)
st.write(descriptions[mode])


# ==========================================
# LANGUAGE SELECTION
# ==========================================

language = st.selectbox(
    "Programming Language",
    ["Python"]
)


# ==========================================
# CODE INPUT
# ==========================================

st.markdown("### Your Code")

code = st.text_area(
    "Code Editor",
    height=300,
    placeholder=(
        "Write or paste your Python code here...\n\n"
        "Example:\n"
        "numbers = [10, 20, 30]\n"
        "print(numbers[5])"
    ),
    key="code_input"
)


# ==========================================
# ERROR MESSAGE INPUT
# ==========================================

error_message = ""

if mode == "Debug My Code":

    st.markdown("### Error Message")

    error_message = st.text_area(
        "Paste your error message",
        height=120,
        placeholder=(
            "Example: IndexError: "
            "list index out of range"
        ),
        key="error_input"
    )


# ==========================================
# ANALYSIS BUTTON
# ==========================================

st.divider()

if st.button(
    "🚀 Analyze with CodeFix AI",
    type="primary"
):

    is_valid, message = validate_input(
        code=code,
        mode=mode,
        error_message=error_message,
        language=language
    )

    if not is_valid:

        st.error(message)

    else:

        st.success(message)

        # ------------------------------
        # STATIC CODE ANALYSIS
        # ------------------------------

        st.markdown("### Python Code Analysis")

        try:

            issues = analyze_python_code(code)

            if issues:

                st.warning(
                    f"Found {len(issues)} potential issue(s)."
                )

                for issue in issues:

                    line = issue.get("line", "Unknown")

                    st.warning(
                        f"**{issue['type']}** "
                        f"(Line {line})\n\n"
                        f"{issue['message']}"
                    )

            else:

                st.success(
                    "No static analysis issues detected."
                )

        except Exception as error:

            st.error("Static analysis failed.")

            with st.expander("Technical details"):
                st.code(str(error))

        # ------------------------------
        # GEMINI AI ANALYSIS
        # ------------------------------

        st.markdown("### Gemini AI Analysis")

        try:

            with st.spinner(
                "CodeFix AI is analysing your code..."
            ):

                ai_result = get_ai_response(
                    code=code,
                    mode=mode,
                    error_message=error_message
                )

            if ai_result:

                st.success("Analysis completed!")

                with st.container(border=True):
                    st.markdown(ai_result)

                st.download_button(
                    label="Download Analysis Report",
                    data=ai_result,
                    file_name="codefix_analysis.txt",
                    mime="text/plain"
                )

            else:

                st.warning(
                    "No response received from Gemini."
                )

        except Exception as error:

            error_text = str(error).lower()

            st.error(
                "AI analysis could not be completed."
            )

            if (
                "api key" in error_text
                or "authentication" in error_text
                or "api_key" in error_text
                or "permission_denied" in error_text
            ):

                st.warning(
                    "Check your Gemini API key and permissions."
                )

            elif (
                "quota" in error_text
                or "resource_exhausted" in error_text
                or "429" in error_text
            ):

                st.warning(
                    "API usage limit reached. Try again later."
                )

            elif (
                "timeout" in error_text
                or "deadline_exceeded" in error_text
            ):

                st.warning(
                    "Request timed out. Please retry."
                )

            else:

                st.warning(
                    "Unexpected error. Check your internet "
                    "connection and API configuration."
                )

            with st.expander("Technical details"):
                st.code(str(error))


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#999999;">

    <b>CodeFix AI</b><br>
    Intelligent Programming Assistant<br><br>

    Built with Python, Streamlit and Generative AI

    </div>
    """,
    unsafe_allow_html=True
)

