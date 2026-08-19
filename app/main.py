import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from app.config import APP_TITLE, VERSION, DEFAULT_BATTLE_PROMPTS
from app.models.schemas import (
    PromptGenerateRequest, AppCreationResult,
    PromptPowerupRequest, OptimizedPromptResult,
    BattleRequest, BattleResult
)
from app.engine.prompt_synthesizer import PromptSynthesizerEngine
from app.engine.battle_judge import BattleJudgeEngine
from app.engine.prompt_optimizer import PromptOptimizerEngine
from app.database import db

app = FastAPI(title=APP_TITLE, version=VERSION)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instantiate AI Engines
synthesizer_engine = PromptSynthesizerEngine()
judge_engine = BattleJudgeEngine()
optimizer_engine = PromptOptimizerEngine()

# Initialize Database on startup
@app.on_event("startup")
def startup_event():
    db.init_db()

# API Endpoints
@app.post("/api/generate", response_model=AppCreationResult)
def generate_app(req: PromptGenerateRequest):
    """
    Synthesizes a complete web application from a prompt.
    """
    try:
        app_result = synthesizer_engine.synthesize_app(
            prompt=req.prompt,
            theme=req.theme or "cyberpunk",
            powerups=req.powerups or []
        )
        # Automatically save generated app to database
        db.save_app_to_db(app_result.dict())
        return app_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/battle", response_model=BattleResult)
def execute_battle(req: BattleRequest):
    """
    Executes a 1v1 Prompt Battle Duel between two prompts.
    """
    try:
        battle_res = judge_engine.evaluate_battle(
            prompt_a=req.prompt_a,
            prompt_b=req.prompt_b,
            name_a=req.combatant_a_name or "Challenger Alpha",
            name_b=req.combatant_b_name or "Challenger Beta",
            theme=req.theme or "cyberpunk"
        )
        # Record battle to SQLite database
        db.record_battle(battle_res.dict())
        # Record winner to leaderboard
        winner_combatant = battle_res.combatant_a if battle_res.winner == 'A' else battle_res.combatant_b
        if battle_res.winner != 'DRAW':
            db.add_leaderboard_entry(
                author=winner_combatant.name,
                prompt=winner_combatant.prompt,
                app_title=winner_combatant.app.title,
                score=winner_combatant.total_score,
                badge="Arena Winner"
            )
        return battle_res
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/optimize", response_model=OptimizedPromptResult)
def optimize_prompt(req: PromptPowerupRequest):
    """
    Enhances a raw prompt using Antigravity Power-Ups.
    """
    try:
        return optimizer_engine.optimize_prompt(
            prompt=req.prompt,
            powerup_types=req.powerup_types
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/presets")
def get_presets():
    """
    Get built-in challenge prompts.
    """
    return DEFAULT_BATTLE_PROMPTS

@app.get("/api/leaderboard")
def get_leaderboard():
    """
    Get top prompt engineers & winning battle apps.
    """
    return db.get_leaderboard()

@app.get("/api/apps")
def list_saved_apps():
    """
    Get recently saved apps.
    """
    return db.get_saved_apps()

@app.get("/api/apps/{app_id}/raw", response_class=HTMLResponse)
def get_raw_app_html(app_id: str):
    """
    Serves the standalone rendered HTML app for sandboxed iframe preview.
    """
    app_data = db.get_app_by_id(app_id)
    if not app_data:
        # Fallback synthesis if temporary preview
        return HTMLResponse("<html><body><h3>App Preview Expired or Not Found</h3></body></html>", status_code=404)
    return HTMLResponse(content=app_data["full_html"], status_code=200)

# Static directory setup
STATIC_DIR = Path(__file__).resolve().parent / "static"
if not STATIC_DIR.exists():
    STATIC_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")
