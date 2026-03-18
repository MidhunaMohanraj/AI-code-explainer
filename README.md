# 🧑‍💻 AI Code Explainer

<div align="center">

![Banner](https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=4,8,20&height=200&section=header&text=AI%20Code%20Explainer&fontSize=50&fontColor=fff&animation=twinkling&fontAlignY=35&desc=Plain-English%20Code%20Explanations%20%7C%2020%2B%20Languages%20%7C%20Bugs%2C%20Complexity%20%26%20Improvements&descAlignY=55&descSize=14)

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.35-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Gemini%201.5%20Flash-Free%20API-4285F4?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/20%2B%20Languages-Supported-22D3EE?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/3%20Skill%20Levels-Beginner%20to%20Expert-a855f7?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge"/>
</p>

<p>
  <b>Paste any code snippet → Get a plain-English explanation, line-by-line breakdown, bug detection, complexity analysis, and an improved rewrite — in seconds.</b><br/>
  Powered by Google Gemini 1.5 Flash. Free API. 20+ languages. 3 explanation levels.
</p>

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [How It Works](#-how-it-works) • [Use Cases](#-use-cases) • [FAQ](#-faq)

</div>

---

## 🌟 Why This Project?

Understanding code you didn't write — or code you wrote 6 months ago — is one of the hardest parts of software development. This tool fixes that:

- 📖 **Explains code in plain English** at the level you need
- 🔍 **Line-by-line breakdown** so nothing is a black box
- 🐛 **Bug detection** catches issues you might miss
- ⚡ **Improvement suggestions** with a refactored version
- 📊 **Big-O complexity** explained without the jargon
- 🎪 **Real-world analogies** that make abstract code click

Perfect for **learning**, **code review**, **onboarding**, and **interview prep**.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📖 **Plain-English Summary** | 2-3 sentence overview of what the code does |
| 🪜 **Step-by-Step Explanation** | How it works, broken into clear numbered steps |
| 🔍 **Line-by-Line Breakdown** | Each block of lines explained individually |
| 🎪 **Real-World Analogy** | Everyday comparison that makes the logic click |
| 🏷️ **Concepts Used** | Programming patterns and concepts identified |
| 🐛 **Bug Detection** | Potential bugs, edge cases, and issues flagged |
| ✨ **Improved Rewrite** | A cleaner version of the code with fixes applied |
| 💡 **Improvement Suggestions** | Specific actionable refactoring tips |
| ⏱️ **Time Complexity** | Big-O analysis with plain explanation |
| 💾 **Space Complexity** | Memory usage analysis |
| 📊 **Complexity Rating** | Simple / Moderate / Complex / Very Complex |
| 🎯 **3 Explanation Levels** | Beginner (ELI5) / Intermediate / Expert |
| 🌍 **20+ Languages** | Python, JS, Java, Go, Rust, SQL, C++, and more |
| ⚡ **4 Built-in Examples** | Quicksort, Debounce, Decorator, SQL Window |
| 📥 **JSON Export** | Download full analysis as structured JSON |

---

## 🖥️ Demo

```
╔══════════════════════════════════════════════════════════════════╗
║  🧑‍💻 AI Code Explainer                                           ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  [Paste code]  [Language: Auto]  [Level: Intermediate]          ║
║  ⚡ Examples: Python-Quicksort | JS-Debounce | SQL-Window        ║
║                                                                  ║
║  ✅ Analysed Python code — 12 lines                              ║
║  📊  12 Lines │ Python │ 0 Bugs ✅ │ Moderate                   ║
║                                                                  ║
║  📖 Explanation  🔍 Line by Line  🐛 Bugs  ⚡ Improvements       ║
║  ──────────────────────────────────────────────────────────────  ║
║                                                                  ║
║  🎯 What This Code Does                                          ║
║  "This is a recursive quicksort implementation that sorts a     ║
║   list by picking a pivot, splitting into smaller/larger        ║
║   groups, and combining the sorted halves."                     ║
║                                                                  ║
║  🎪 Real-World Analogy                                           ║
║  "Like sorting a deck of cards by picking one card as a         ║
║   reference, splitting the rest into 'lower' and 'higher'       ║
║   piles, then repeating for each pile."                         ║
║                                                                  ║
║  ⏱️ Time: O(n log n) average │ 💾 Space: O(n)                    ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## 📦 Installation

### Prerequisites
- Python 3.9+ → [Download](https://www.python.org/downloads/)
- Free Gemini API key → [Get here](https://aistudio.google.com) *(no credit card)*

### Step 1 — Clone
```bash
git clone https://github.com/YOUR_USERNAME/ai-code-explainer.git
cd ai-code-explainer
```

### Step 2 — Virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install
```bash
pip install -r requirements.txt
```

### Step 4 — Run
```bash
streamlit run app.py
```

Opens at **http://localhost:8501** 🎉

> ✅ Only **2 pip dependencies** — the lightest possible stack!

---

## 🧠 How It Works

```
┌──────────────────────────────────────────────────────────────┐
│  User pastes code + selects language + explanation level     │
└──────────────────────────┬───────────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────────┐
│  Prompt Engineering                                          │
│  • Structured JSON prompt with 12 output fields             │
│  • Level-adjusted language (ELI5 vs Expert)                 │
│  • Low temperature (0.2) for consistent, factual output     │
└──────────────────────────┬───────────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────────┐
│  Gemini 1.5 Flash                                            │
│  • Analyses code structure, logic, and patterns             │
│  • Detects language automatically                           │
│  • Generates all 12 output fields in one API call          │
│  • Returns structured JSON                                  │
└──────────────────────────┬───────────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────────┐
│  JSON Parser + Streamlit UI                                  │
│  • Renders across 5 tabs                                    │
│  • Syntax-highlighted improved code                         │
│  • Downloadable JSON export                                  │
└──────────────────────────────────────────────────────────────┘
```

### Why structured JSON output?

Instead of asking Gemini to "explain this code" and getting free-form text, this project uses **structured prompt engineering** — asking for a specific JSON schema with 12 fields. This gives:
- Consistent, parseable output every time
- Ability to render each section in dedicated UI components
- Easy export and downstream use of the analysis

---

## 🎯 Explanation Levels

| Level | Audience | Style |
|---|---|---|
| 🧒 **Beginner (ELI5)** | First-time coders, students | Analogies, zero jargon, super simple |
| 👨‍💻 **Intermediate** | Junior/mid devs | Logic-focused, patterns explained |
| 🧠 **Expert / Senior** | Senior devs, architects | Trade-offs, edge cases, architecture |

---

## 💡 Use Cases

| Scenario | How This Helps |
|---|---|
| 📚 **Learning** | Understand code examples from tutorials instantly |
| 🔎 **Code Review** | Spot bugs and improvements before merging PRs |
| 🧑‍🏫 **Teaching** | Generate student-friendly explanations for any snippet |
| 🏛️ **Legacy Code** | Decode undocumented functions written years ago |
| 🎤 **Interview Prep** | Understand algorithms and explain their complexity |
| 🤝 **Onboarding** | New devs ramp up on unfamiliar codebases faster |
| 🌍 **Cross-language** | Understand code written in a language you don't know |

---

## 🌍 Supported Languages

Python · JavaScript · TypeScript · Java · C · C++ · C# · Go · Rust · Ruby · PHP · Swift · Kotlin · R · SQL · Bash/Shell · HTML/CSS · Solidity · Dart · Scala · MATLAB · and more via auto-detect

---

## 📁 Project Structure

```
ai-code-explainer/
│
├── app.py              # 🧠 Full Streamlit app — all logic in one file
├── requirements.txt    # 📦 Just 2 dependencies
├── .gitignore          # 🚫 Excluded files
├── LICENSE             # 📄 MIT License
└── README.md           # 📖 You are here
```

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| [Streamlit](https://streamlit.io) | 1.35 | Web UI |
| [Google Gemini](https://aistudio.google.com) | 1.5 Flash | Code analysis & explanation |

Only **2 pip installs** — anyone can run this in under 2 minutes.

---

## 🤔 FAQ

**Q: What's the most useful explanation level?**
> Intermediate works best for most developers. Use Beginner when learning a new concept, Expert when reviewing architecture decisions.

**Q: Can it handle large files?**
> Best results with snippets under 200 lines. Very large files may hit token limits. For large codebases, paste individual functions or classes.

**Q: How accurate is the bug detection?**
> Good at catching common issues — type errors, off-by-one, missing null checks, inefficiencies. Not a replacement for a linter or static analyser. Always review suggestions critically.

**Q: Can I use it for code I don't understand at all?**
> Yes — that's one of its best use cases! Paste any mystery function and choose Beginner level for maximum clarity.

**Q: Is the improved code safe to use in production?**
> Review it carefully before using. Treat it as a starting point, not a finished product. The AI may not know your full codebase context.

**Q: What if it gets the language wrong?**
> Select the language manually from the sidebar dropdown instead of using Auto-detect.

---

## 🗺️ Roadmap

- [ ] 📁 Upload a `.py` / `.js` file directly instead of pasting
- [ ] 🔄 Side-by-side diff view of original vs improved code
- [ ] 🧪 Auto-generate unit tests for the pasted function
- [ ] 📚 "Learn more" links for each concept detected
- [ ] 🌐 Share analysis via unique URL
- [ ] 🖥️ VS Code extension version
- [ ] 🤖 Compare explanations across multiple models

---

## 🤝 Contributing

1. Fork this repo
2. Create a branch: `git checkout -b feature/your-idea`
3. Commit: `git commit -m 'feat: your feature'`
4. Push & open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- [Google Gemini](https://aistudio.google.com) — for the powerful free multimodal API
- [Streamlit](https://streamlit.io) — for making Python apps effortless

---

<div align="center">

**⭐ Found this useful? Star the repo — it helps a lot!**

Made with ❤️ and Python

![Footer](https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=4,8,20&height=100&section=footer)

</div>
