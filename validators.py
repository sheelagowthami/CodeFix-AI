
import ast
from io import StringIO

from pyflakes.api import check
from pyflakes.reporter import Reporter


# ==========================================
# CONFIGURATION
# ==========================================

SUPPORTED_MODES = [
    "Debug My Code",
    "Explain My Code",
    "Improve My Code",
    "Generate Test Cases"
]

SUPPORTED_LANGUAGES = ["Python"]

MAX_CODE_LENGTH = 50000


# ==========================================
# INPUT VALIDATION
# ==========================================

def validate_input(
    code,
    mode,
    error_message="",
    language="Python"
):

    # Check empty input
    if not code or not code.strip():

        return False, "Please enter your Python code."

    # Check programming language
    if language not in SUPPORTED_LANGUAGES:

        return False, "Unsupported programming language."

    # Check selected tool
    if mode not in SUPPORTED_MODES:

        return False, "Invalid AI tool selected."

    # Check code length
    if len(code) > MAX_CODE_LENGTH:

        return False, (
            "Code is too large. "
            "Please enter a smaller code sample."
        )

    # Debug tool requires an error message
    if mode == "Debug My Code":

        if not error_message or not error_message.strip():

            return False, (
                "Please enter the error message "
                "to debug your code."
            )

    # Check Python syntax
    try:

        ast.parse(code)

    except SyntaxError as error:

        return False, (
            f"Syntax Error at line {error.lineno}: "
            f"{error.msg}"
        )

    return True, "Input validation successful."


# ==========================================
# PYTHON STATIC ANALYSIS
# ==========================================

def analyze_python_code(code):

    issues = []

    # STEP 1: Check syntax
    try:

        ast.parse(code)

    except SyntaxError as error:

        return [{
            "type": "Syntax Error",
            "message": error.msg,
            "line": error.lineno
        }]

    # STEP 2: Run Pyflakes
    output = StringIO()

    reporter = Reporter(output, output)

    check(
        code,
        "<user_code>",
        reporter
    )

    # STEP 3: Process Pyflakes output
    for line in output.getvalue().splitlines():

        parts = line.split(":", 3)

        if len(parts) == 4:

            try:

                line_number = int(parts[1])

            except ValueError:

                line_number = None

            message = parts[3].strip()

            # Normalize unused import message
            if "imported but unused" in message.lower():

                message = message.replace(
                    "imported but unused",
                    "unused import"
                )

            issues.append({
                "type": "Code Issue",
                "message": message,
                "line": line_number
            })

    return issues
