import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = os.path.join(BASE_DIR, "prompt_wars.db")

APP_TITLE = "Prompt Wars - AI App Creation Arena"
VERSION = "1.0.0"

# AI Configuration (Optional Gemini / OpenAI key integration, falls back to Antigravity Local Synthesizer)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

DEFAULT_BATTLE_PROMPTS = [
    {
        "id": "cyberpunk_dash",
        "title": "Cyberpunk Analytics Dashboard",
        "category": "Dashboard",
        "description": "Create an interactive sci-fi analytics dashboard with real-time graphs, neon glowing metrics, and status badges.",
        "difficulty": "Medium"
    },
    {
        "id": "quantum_synth",
        "title": "Quantum Audio Synthesizer",
        "category": "Audio & Web WebAudio",
        "description": "Build a visual interactive audio synthesizer widget with frequency controls, play/pause oscillators, and waveform visualizer.",
        "difficulty": "Hard"
    },
    {
        "id": "ai_task_kanban",
        "title": "Holographic Kanban Task Board",
        "category": "Productivity",
        "description": "Build a futuristic drag-and-drop Kanban task board with glassmorphism cards, priority tags, and automated task stats.",
        "difficulty": "Easy"
    },
    {
        "id": "game_arcade",
        "title": "Neon Retro Mini-Arcade",
        "category": "Gaming",
        "description": "Create a canvas or HTML-based retro space dodger arcade mini-game with score tracking and high-contrast visuals.",
        "difficulty": "Master"
    }
]
