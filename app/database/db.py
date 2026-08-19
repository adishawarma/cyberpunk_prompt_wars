import sqlite3
import json
import datetime
from app.config import DATABASE_PATH

def init_db():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Saved Apps table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS saved_apps (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        prompt TEXT NOT NULL,
        full_html TEXT NOT NULL,
        theme TEXT,
        score REAL,
        created_at TEXT
    )
    """)

    # Battles log table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS battles (
        id TEXT PRIMARY KEY,
        winner TEXT NOT NULL,
        combatant_a_name TEXT,
        combatant_b_name TEXT,
        prompt_a TEXT,
        prompt_b TEXT,
        score_a REAL,
        score_b REAL,
        verdict TEXT,
        created_at TEXT
    )
    """)

    # Leaderboard table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS leaderboard (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author TEXT NOT NULL,
        prompt TEXT NOT NULL,
        app_title TEXT NOT NULL,
        score REAL NOT NULL,
        badge TEXT,
        created_at TEXT
    )
    """)

    # Insert default seed leaderboard entries if empty
    cursor.execute("SELECT COUNT(*) FROM leaderboard")
    if cursor.fetchone()[0] == 0:
        seed_entries = [
            ("CyberViper", "Build a futuristic audio synth with live WebAudio oscillator & oscilloscope", "PulseWave Quantum Synthesizer", 98.4, "Grandmaster"),
            ("NeonCoder", "Cyberpunk analytics dashboard with glowing metrics and telemetry console", "Nexus Cyber Matrix", 96.8, "Master"),
            ("AntigravityPro", "Holographic drag-and-drop Kanban task system with neon tags", "HoloTask Kanban System", 95.2, "Elite"),
            ("ZeroCool", "Retro canvas space dodger mini-arcade game with score tracking", "Cyber Dodger Arcade", 93.7, "Challenger")
        ]
        for author, prompt, title, score, badge in seed_entries:
            cursor.execute(
                "INSERT INTO leaderboard (author, prompt, app_title, score, badge, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (author, prompt, title, score, badge, datetime.datetime.now().strftime("%Y-%m-%d"))
            )

    conn.commit()
    conn.close()

def save_app_to_db(app_data: dict):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR REPLACE INTO saved_apps (id, title, prompt, full_html, theme, score, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        app_data.get("id"),
        app_data.get("title"),
        app_data.get("prompt"),
        app_data.get("full_html"),
        app_data.get("theme", "cyberpunk"),
        app_data.get("score", 90.0),
        app_data.get("created_at", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    ))
    conn.commit()
    conn.close()

def get_saved_apps():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, prompt, score, created_at FROM saved_apps ORDER BY created_at DESC LIMIT 20")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "title": r[1], "prompt": r[2], "score": r[3], "created_at": r[4]} for r in rows]

def get_app_by_id(app_id: str):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, prompt, full_html, theme, score, created_at FROM saved_apps WHERE id = ?", (app_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            "id": row[0], "title": row[1], "prompt": row[2], "full_html": row[3],
            "theme": row[4], "score": row[5], "created_at": row[6]
        }
    return None

def record_battle(battle_data: dict):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO battles (id, winner, combatant_a_name, combatant_b_name, prompt_a, prompt_b, score_a, score_b, verdict, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        battle_data["battle_id"],
        battle_data["winner"],
        battle_data["combatant_a"]["name"],
        battle_data["combatant_b"]["name"],
        battle_data["combatant_a"]["prompt"],
        battle_data["combatant_b"]["prompt"],
        battle_data["combatant_a"]["total_score"],
        battle_data["combatant_b"]["total_score"],
        battle_data["referee_verdict"],
        battle_data["battle_time"]
    ))
    conn.commit()
    conn.close()

def get_leaderboard():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT author, prompt, app_title, score, badge, created_at FROM leaderboard ORDER BY score DESC LIMIT 15")
    rows = cursor.fetchall()
    conn.close()
    return [{
        "author": r[0], "prompt": r[1], "app_title": r[2], "score": r[3], "badge": r[4], "created_at": r[5]
    } for r in rows]

def add_leaderboard_entry(author: str, prompt: str, app_title: str, score: float, badge: str = "Challenger"):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO leaderboard (author, prompt, app_title, score, badge, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (author, prompt, app_title, score, badge, datetime.datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()
