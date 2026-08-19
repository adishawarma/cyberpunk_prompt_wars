# PROMPT WARS - AI App Creation Arena & Prompt Sandbox

**Prompt Wars** is a high-tech Python web application designed to demonstrate how prompt engineering and AI coding engines (like Antigravity) can empower anyone to build interactive apps, compare prompt directives in 1v1 duels, optimize prompts, and evaluate AI-synthesized software in real-time.

![Prompt Wars Banner](https://img.shields.io/badge/PROMPT-WARS-00ffcc?style=for-the-badge&logo=fastapi)
![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)

---

## ⚡ Features

1. **⚔️ 1v1 Prompt Battle Arena**:
   - Compete prompt-vs-prompt or prompt-vs-AI.
   - Live split-screen sandboxed execution rendering generated web applications in real-time.
   - **AI Referee**: Evaluates UI/UX aesthetics, functionality richness, code cleanliness, prompt efficiency, and innovation.

2. **✨ Antigravity Studio (App Creator Workbench)**:
   - Enter a prompt directive, select a design theme (Cyberpunk, Glassmorphism, Synthwave), and toggle Antigravity Power-Ups.
   - Live sandboxed iframe preview of the generated web application.
   - Source code inspector (HTML, CSS, JS).
   - One-click export as standalone executable `.html` applications.

3. **🚀 Prompt Power-Up Optimizer Lab**:
   - Supercharge simple prompts using Antigravity prompt modifiers (Design Tokens, Micro-animations, Anti-MVP details, Stateful Interactivity).
   - Real-time power level calculator and copy/transfer shortcuts.

4. **🏆 Hall of Fame & Leaderboard**:
   - Global leaderboard stored in SQLite tracking top prompt engineers, winning apps, score benchmarks, and badges.

---

## 📁 Project Structure

```
nexus_submisson/
├── app/
│   ├── config.py                 # Application configuration & presets
│   ├── database/                 # SQLite storage layer
│   │   └── db.py                 # Database setup, apps & battle logger
│   ├── engine/                   # AI Code Generation & Scoring
│   │   ├── prompt_synthesizer.py # App synthesis engine (HTML/CSS/JS)
│   │   ├── battle_judge.py       # 5-dimensional referee evaluator
│   │   └── prompt_optimizer.py   # Antigravity prompt enhancer
│   ├── models/                   # Pydantic API Schemas
│   │   └── schemas.py
│   ├── static/                   # Futuristic Cyberpunk Web UI
│   │   ├── index.html
│   │   ├── css/styles.css
│   │   └── js/
│   │       ├── app.js            # Router & Toast manager
│   │       ├── arena.js          # 1v1 duel execution & score radar
│   │       └── studio.js         # Single app generator & code view
│   └── main.py                   # FastAPI REST server
├── requirements.txt              # Dependencies
├── run.py                        # One-click launcher script
└── README.md                     # Documentation
```

---

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Launch Prompt Wars
```bash
python run.py
```
Or run directly with uvicorn:
```bash
uvicorn app.main:app --reload --port 8000
```

### 3. Open Web UI
Navigate to `http://127.0.0.1:8000` in your web browser.

---

## 🌐 API Overview

- `POST /api/generate` - Synthesizes complete standalone web apps from prompt directives.
- `POST /api/battle` - Executes 1v1 prompt battle duel, evaluates score breakdown & declares winner.
- `POST /api/optimize` - Enhances prompt with Antigravity powerups.
- `GET /api/leaderboard` - Fetches global prompt engineering leaderboard.
- `GET /api/presets` - Returns challenge battle prompts.
- `GET /api/apps/{app_id}/raw` - Serves sandboxed preview iframe HTML.
