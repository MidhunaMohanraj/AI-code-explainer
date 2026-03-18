"""
app.py — AI Code Explainer
Paste any code → Get plain-English explanation, line-by-line breakdown,
complexity analysis, bug detection, and improvement suggestions.
100% free using Google Gemini (free tier).
"""

import streamlit as st
import google.generativeai as genai
import json
import re

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="🧑‍💻",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
  html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
  .main { background: #07080d; }

  .hero {
    background: linear-gradient(135deg, #0a0f1a 0%, #07080d 55%, #0a0f08 100%);
    border: 1px solid #1a2030;
    border-radius: 16px;
    padding: 36px 40px;
    text-align: center;
    margin-bottom: 24px;
  }
  .hero h1 { font-size: 42px; font-weight: 700; color: #fff; margin: 0 0 8px; }
  .hero p  { color: #64748b; font-size: 15px; margin: 0; }

  .explain-box {
    background: #0b0d18;
    border: 1px solid #1a2030;
    border-left: 4px solid #22d3ee;
    border-radius: 0 12px 12px 0;
    padding: 20px 24px;
    font-size: 15px;
    line-height: 1.85;
    color: #cbd5e1;
    margin-bottom: 16px;
  }
  .line-block {
    background: #080a12;
    border: 1px solid #1a2030;
    border-radius: 8px;
    padding: 12px 16px;
    margin: 6px 0;
    display: flex;
    gap: 16px;
    align-items: flex-start;
  }
  .line-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #4f46e5;
    font-weight: 700;
    min-width: 32px;
    padding-top: 2px;
  }
  .line-code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    color: #94a3b8;
    padding: 2px 8px;
    background: #0f1020;
    border-radius: 4px;
    white-space: pre;
    max-width: 320px;
    overflow-x: auto;
  }
  .line-explain {
    font-size: 13px;
    color: #cbd5e1;
    line-height: 1.6;
    flex: 1;
  }
  .bug-card {
    background: #150a0a;
    border: 1px solid #7f1d1d;
    border-left: 4px solid #ef4444;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 8px 0;
    font-size: 13px;
    color: #fca5a5;
    line-height: 1.7;
  }
  .suggestion-card {
    background: #0a130a;
    border: 1px solid #14532d;
    border-left: 4px solid #22c55e;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 8px 0;
    font-size: 13px;
    color: #86efac;
    line-height: 1.7;
  }
  .complexity-badge {
    display: inline-block;
    padding: 6px 18px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
  }
  .stat-card {
    background: #0b0d18;
    border: 1px solid #1a2030;
    border-radius: 10px;
    padding: 16px;
    text-align: center;
  }
  .stat-val   { font-size: 26px; font-weight: 700; color: #22d3ee; }
  .stat-label { font-size: 10px; color: #475569; text-transform: uppercase;
                letter-spacing: 1.5px; margin-top: 4px; }
  .concept-chip {
    display: inline-block;
    background: #0f1020;
    border: 1px solid #2a2a50;
    color: #818cf8;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin: 3px;
  }
  div.stButton > button {
    background: linear-gradient(135deg, #0e7490, #22d3ee);
    color: #07080d;
    font-weight: 700;
    border: none;
    border-radius: 10px;
    padding: 13px 28px;
    font-size: 15px;
    width: 100%;
  }
  div.stButton > button:hover { opacity: 0.85; }
  .stSelectbox > div, .stTextArea textarea {
    background: #0b0d18 !important;
    border-color: #1a2030 !important;
    color: #e2e8f0 !important;
    font-family: 'JetBrains Mono', monospace !important;
  }
</style>
""", unsafe_allow_html=True)

# ── Language options ───────────────────────────────────────────────────────────
LANGUAGES = [
    "Auto-detect", "Python", "JavaScript", "TypeScript", "Java", "C", "C++",
    "C#", "Go", "Rust", "Ruby", "PHP", "Swift", "Kotlin", "R", "SQL",
    "Bash/Shell", "HTML/CSS", "Solidity", "Dart", "Scala", "MATLAB",
]

EXPLAIN_LEVELS = {
    "🧒 Beginner (ELI5)":        "Explain like I'm a complete beginner — use simple analogies, no jargon",
    "👨‍💻 Intermediate Developer": "Assume basic programming knowledge — explain logic and patterns clearly",
    "🧠 Expert / Senior Dev":    "Assume deep expertise — focus on architecture, trade-offs, and edge cases",
}

EXAMPLE_SNIPPETS = {
    "Python — Quicksort": """\
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left  = [x for x in arr if x < pivot]
    mid   = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)
""",
    "JavaScript — Debounce": """\
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}
""",
    "Python — Decorator": """\
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__!r} took {end - start:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
""",
    "SQL — Window Function": """\
SELECT
    employee_id,
    department,
    salary,
    AVG(salary) OVER (PARTITION BY department) AS dept_avg,
    salary - AVG(salary) OVER (PARTITION BY department) AS diff_from_avg,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS salary_rank
FROM employees;
""",
}

# ── Gemini analysis ────────────────────────────────────────────────────────────
def analyse_code(code: str, language: str, level_key: str, api_key: str) -> dict:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(
        "gemini-1.5-flash",
        generation_config={"temperature": 0.2, "max_output_tokens": 3000},
    )
    level_desc = EXPLAIN_LEVELS[level_key]

    prompt = f"""You are an expert programming tutor. Analyse this code and return a JSON object.

LANGUAGE: {language}
EXPLANATION LEVEL: {level_desc}

CODE:
```
{code}
```

Return ONLY this JSON structure (no markdown, no explanation outside JSON):
{{
  "language_detected": "detected programming language name",
  "summary": "2-3 sentence plain English summary of what this code does overall",
  "purpose": "one sentence — what problem does this code solve?",
  "how_it_works": "step-by-step explanation in 4-6 bullet points using simple language appropriate to the level",
  "line_by_line": [
    {{"lines": "1-3", "code": "first few chars of that line", "explanation": "what these lines do"}}
  ],
  "concepts": ["list", "of", "programming", "concepts", "used"],
  "time_complexity": "Big-O time complexity with explanation",
  "space_complexity": "Big-O space complexity with explanation",
  "complexity_rating": "Simple | Moderate | Complex | Very Complex",
  "bugs": [
    "Describe any bug or issue found (empty list if none)"
  ],
  "improvements": [
    "Specific improvement suggestion 1",
    "Specific improvement suggestion 2"
  ],
  "improved_code": "A rewritten version of the code with improvements applied (keep same logic)",
  "analogy": "A real-world analogy that explains what this code does in everyday terms",
  "beginner_tip": "One key concept a beginner should learn from this code"
}}

For line_by_line: group related consecutive lines together (max 8 groups).
Make explanations match the level: {level_desc}."""

    response = model.generate_content(prompt)
    raw = response.text.strip()
    raw = re.sub(r"^```json\s*|^```\s*|\s*```$", "", raw, flags=re.MULTILINE).strip()
    return json.loads(raw)

def count_lines(code: str) -> int:
    return len([l for l in code.split("\n") if l.strip()])

def count_tokens_approx(code: str) -> int:
    return len(code.split()) * 4 // 3

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧑‍💻 Code Explainer")
    st.markdown("---")

    st.markdown("### 🔑 Gemini API Key")
    api_key = st.text_input(
        "Free Gemini API Key",
        type="password",
        placeholder="AIza...",
        help="Get FREE at https://aistudio.google.com — no credit card!"
    )
    if not api_key:
        st.info("🆓 Get a **free** key at [aistudio.google.com](https://aistudio.google.com)")

    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    language   = st.selectbox("Language", LANGUAGES)
    level_key  = st.selectbox("Explanation Level", list(EXPLAIN_LEVELS.keys()))
    show_improved = st.checkbox("Show improved code", value=True)

    st.markdown("---")
    st.markdown("### 📚 What You Get")
    st.markdown("""
✅ Plain-English summary  
✅ Step-by-step explanation  
✅ Line-by-line breakdown  
✅ Concepts used  
✅ Time & space complexity  
✅ Bug detection  
✅ Improvement suggestions  
✅ Improved code rewrite  
✅ Real-world analogy  
    """)

    st.markdown("---")
    st.markdown("### 💡 Supported Languages")
    st.markdown("Python · JS · TS · Java · C/C++ · Go · Rust · SQL · Bash · and more")

# ── Main UI ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>🧑‍💻 AI Code Explainer</h1>
  <p>Paste any code snippet → Get a plain-English explanation, line-by-line breakdown, bugs, complexity & improvements</p>
</div>
""", unsafe_allow_html=True)

# ── Example selector ───────────────────────────────────────────────────────────
st.markdown("**⚡ Try an example:**")
ex_cols = st.columns(len(EXAMPLE_SNIPPETS))
for i, (label, snippet) in enumerate(EXAMPLE_SNIPPETS.items()):
    with ex_cols[i]:
        if st.button(label, key=f"ex_{i}"):
            st.session_state["code_input"] = snippet

# ── Code input ─────────────────────────────────────────────────────────────────
code_input = st.text_area(
    "📋 Paste your code here",
    value=st.session_state.get("code_input", ""),
    height=260,
    placeholder="# Paste any code here — Python, JavaScript, SQL, Java, Go, Rust...\n\ndef example():\n    pass",
    label_visibility="visible",
)

explain_clicked = st.button("🧠 Explain This Code")

# ── Results ────────────────────────────────────────────────────────────────────
if explain_clicked:
    code = code_input.strip()
    if len(code) < 5:
        st.warning("⚠️ Please paste some code first.")
    elif not api_key:
        st.error("⚠️ Please add your free Gemini API key in the sidebar.")
    else:
        with st.spinner("🤖 Analysing your code..."):
            try:
                result = analyse_code(code, language, level_key, api_key)
            except json.JSONDecodeError:
                st.error("Could not parse AI response. Please try again.")
                st.stop()
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.stop()

        detected_lang = result.get("language_detected", language)
        st.success(f"✅ Analysed {detected_lang} code — {count_lines(code)} lines")

        # ── Stats row ──────────────────────────────────────────────────────────
        complexity_colors = {
            "Simple":       "#22c55e",
            "Moderate":     "#f59e0b",
            "Complex":      "#f97316",
            "Very Complex": "#ef4444",
        }
        cr    = result.get("complexity_rating", "Moderate")
        color = complexity_colors.get(cr, "#94a3b8")

        s1, s2, s3, s4 = st.columns(4)
        with s1:
            st.markdown(f'<div class="stat-card"><div class="stat-val">{count_lines(code)}</div><div class="stat-label">Lines of Code</div></div>', unsafe_allow_html=True)
        with s2:
            st.markdown(f'<div class="stat-card"><div class="stat-val">{detected_lang}</div><div class="stat-label">Language</div></div>', unsafe_allow_html=True)
        with s3:
            bugs = result.get("bugs", [])
            bug_val = f"{len(bugs)} Found" if bugs else "None ✅"
            bug_color = "#ef4444" if bugs else "#22c55e"
            st.markdown(f'<div class="stat-card"><div class="stat-val" style="color:{bug_color};">{bug_val}</div><div class="stat-label">Bugs / Issues</div></div>', unsafe_allow_html=True)
        with s4:
            st.markdown(f'<div class="stat-card"><div class="stat-val"><span class="complexity-badge" style="background:{color}22;color:{color};border:1px solid {color}44;">{cr}</span></div><div class="stat-label">Complexity</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Tabs ───────────────────────────────────────────────────────────────
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📖 Explanation", "🔍 Line by Line", "🐛 Bugs & Fixes", "⚡ Improvements", "📊 Analysis"
        ])

        with tab1:
            st.markdown("### 🎯 What This Code Does")
            st.markdown(f'<div class="explain-box">{result.get("summary","")}</div>', unsafe_allow_html=True)

            st.markdown("### 🎪 Real-World Analogy")
            st.markdown(f'<div class="explain-box" style="border-left-color:#a78bfa;">💡 {result.get("analogy","")}</div>', unsafe_allow_html=True)

            st.markdown("### 🪜 How It Works — Step by Step")
            how = result.get("how_it_works", "")
            if isinstance(how, list):
                for step in how:
                    st.markdown(f'<div class="explain-box" style="padding:12px 20px;margin-bottom:8px;">▶ {step}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="explain-box">{how}</div>', unsafe_allow_html=True)

            st.markdown("### 🏷️ Concepts Used")
            concepts = result.get("concepts", [])
            chips = "".join([f'<span class="concept-chip">{c}</span>' for c in concepts])
            st.markdown(chips, unsafe_allow_html=True)

            if result.get("beginner_tip"):
                st.markdown("<br>", unsafe_allow_html=True)
                st.info(f"💡 **Beginner Tip:** {result['beginner_tip']}")

        with tab2:
            st.markdown("### 🔍 Line-by-Line Breakdown")
            line_by_line = result.get("line_by_line", [])
            if line_by_line:
                for item in line_by_line:
                    lines_label = item.get("lines", "")
                    code_preview = item.get("code", "")
                    explanation  = item.get("explanation", "")
                    st.markdown(f"""
<div class="line-block">
  <div class="line-num">L{lines_label}</div>
  <div style="flex:1;">
    <div class="line-code">{code_preview}</div>
    <div class="line-explain" style="margin-top:6px;">{explanation}</div>
  </div>
</div>""", unsafe_allow_html=True)
            else:
                st.info("Line-by-line breakdown not available for this snippet.")

        with tab3:
            st.markdown("### 🐛 Bugs & Issues Detected")
            bugs = result.get("bugs", [])
            if bugs and any(b.strip() for b in bugs):
                for bug in bugs:
                    if bug.strip():
                        st.markdown(f'<div class="bug-card">🐛 {bug}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="suggestion-card">✅ No obvious bugs detected in this snippet!</div>', unsafe_allow_html=True)

            if show_improved and result.get("improved_code"):
                st.markdown("### ✨ Improved Version")
                st.code(result["improved_code"], language=detected_lang.lower() if detected_lang != "Auto-detect" else "python")

        with tab4:
            st.markdown("### 💡 Improvement Suggestions")
            improvements = result.get("improvements", [])
            for imp in improvements:
                if imp.strip():
                    st.markdown(f'<div class="suggestion-card">✅ {imp}</div>', unsafe_allow_html=True)

            if show_improved and result.get("improved_code"):
                st.markdown("### 🔁 Refactored Code")
                st.code(result["improved_code"], language=detected_lang.lower() if detected_lang != "Auto-detect" else "python")
                st.caption("Copy this improved version and use it directly in your project.")

        with tab5:
            st.markdown("### 📊 Complexity Analysis")

            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="stat-card">', unsafe_allow_html=True)
                st.markdown(f'<div class="stat-label">⏱ Time Complexity</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="font-size:15px;color:#22d3ee;margin-top:8px;">{result.get("time_complexity","—")}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            with c2:
                st.markdown('<div class="stat-card">', unsafe_allow_html=True)
                st.markdown(f'<div class="stat-label">💾 Space Complexity</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="font-size:15px;color:#22d3ee;margin-top:8px;">{result.get("space_complexity","—")}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("### 🎯 Purpose")
            st.markdown(f'<div class="explain-box" style="border-left-color:#22c55e;">{result.get("purpose","")}</div>', unsafe_allow_html=True)

            # Raw JSON export
            with st.expander("🗂️ View raw analysis JSON"):
                st.json(result)

            st.download_button(
                "⬇️ Download Full Analysis (.json)",
                data=json.dumps(result, indent=2),
                file_name="code_analysis.json",
                mime="application/json",
            )

else:
    # Empty state
    st.markdown("""
<div style="text-align:center;padding:50px 20px;">
  <div style="font-size:64px;margin-bottom:16px;">🧑‍💻</div>
  <h3 style="color:#475569;">Paste any code above and click Explain</h3>
  <p style="color:#334155;font-size:14px;max-width:520px;margin:0 auto;">
    Works with any programming language. Great for understanding legacy code,
    learning new patterns, reviewing PRs, or preparing for interviews.
  </p>
</div>
""", unsafe_allow_html=True)
