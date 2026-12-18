
import streamlit as st
import ast
import re

st.set_page_config(
    page_title="AI Debugging Assistant",
    page_icon="🐞",
    layout="wide"
)

st.title("🐞 AI-Assisted Debugging System")
st.caption("Detect bugs • Understand errors • Improve code")

st.markdown("---")

st.subheader("Upload or paste your code")

language = st.selectbox(
    "Select programming language",
    ["Python", "JavaScript", "SQL"]
)

uploaded = st.file_uploader(
    "Upload your code file",
    type=["py", "js", "sql"]
)

default_code = ""
if uploaded:
    default_code = uploaded.getvalue().decode("utf-8", errors="replace")

code = st.text_area(
    "Your source code",
    value=default_code,
    height=300,
    placeholder="Paste your code here..."
)

if st.button("🔍 Analyze Code", type="primary"):
    if not code.strip():
        st.warning("Please enter or upload code first.")
    else:
        issues = []

        if language == "Python":
            try:
                ast.parse(code)
                st.success("Python syntax check passed!")
            except SyntaxError as error:
                issues.append(
                    f"Syntax error at line {error.lineno}: {error.msg}"
                )

            if re.search(r"except\s*:", code):
                issues.append("Bare except detected. Catch specific exceptions.")

            if re.search(r"\beval\s*\(", code):
                issues.append("Use of eval() detected. Review security risks.")

            if "== None" in code:
                issues.append("Use 'is None' instead of '== None'.")

        elif language == "JavaScript":
            if re.search(r"\bvar\b", code):
                issues.append("Consider using let or const instead of var.")

            if re.search(r"==(?!=)", code):
                issues.append("Review loose equality (==). Consider ===.")

            if re.search(r"console\.log", code):
                issues.append("Debug console.log statement detected.")

            if re.search(r"innerHTML\s*=", code):
                issues.append("Review innerHTML assignments for XSS risks.")

        elif language == "SQL":
            if re.search(r"password\s+TEXT", code, re.I):
                issues.append("Plaintext password storage detected.")

            if re.search(r"\+\s*username\s*\+", code, re.I):
                issues.append("Possible SQL injection through concatenation.")

            if re.search(r"SELECT\s+\*", code, re.I):
                issues.append("SELECT * detected. Specify required columns.")

        st.markdown("---")
        st.subheader("Analysis Report")

        if issues:
            st.error(f"{len(issues)} potential issue(s) detected.")

            for i, issue in enumerate(issues, 1):
                st.write(f"**{i}.** {issue}")

            st.info("Review the suggested fixes before using your code.")
        else:
            st.success("No issues detected by the available checks.")

        st.caption(
            "Note: This is a rule-based static analysis demo, "
            "not a full AI model or a guarantee of bug-free code."
        )

st.markdown("---")
st.caption("Program 06 | AI-Assisted Software Development Lab")
