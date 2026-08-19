from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class PromptGenerateRequest(BaseModel):
    prompt: str = Field(..., description="The user prompt describing the app to build")
    theme: Optional[str] = Field("cyberpunk", description="Design theme: cyberpunk, glassmorphism, minimal, synthwave, futuristic")
    powerups: Optional[List[str]] = Field(default=[], description="List of prompt powerups applied")
    model: Optional[str] = Field("antigravity-v1", description="AI Model engine choice")

class AppCreationResult(BaseModel):
    id: str
    prompt: str
    title: str
    description: str
    html_code: str
    css_code: str
    js_code: str
    full_html: str
    theme: str
    score: float
    created_at: str
    tags: List[str]

class PromptPowerupRequest(BaseModel):
    prompt: str
    powerup_types: List[str] = Field(default=["design_system", "micro_animations", "anti_mvp", "interactivity"])

class OptimizedPromptResult(BaseModel):
    original_prompt: str
    optimized_prompt: str
    enhancements_added: List[str]
    estimated_power_level: int
    recommended_tags: List[str]

class BattleRequest(BaseModel):
    challenge_id: Optional[str] = None
    prompt_a: str = Field(..., description="Prompt from Combatant A")
    prompt_b: str = Field(..., description="Prompt from Combatant B")
    combatant_a_name: Optional[str] = "Challenger Alpha"
    combatant_b_name: Optional[str] = "Challenger Beta"
    theme: Optional[str] = "cyberpunk"

class ScoreBreakdown(BaseModel):
    design_aesthetics: float
    functionality_richness: float
    code_cleanliness: float
    prompt_efficiency: float
    innovation: float

class CombatantResult(BaseModel):
    name: str
    prompt: str
    app: AppCreationResult
    total_score: float
    breakdown: ScoreBreakdown
    judge_commentary: str

class BattleResult(BaseModel):
    battle_id: str
    winner: str # 'A', 'B', or 'DRAW'
    combatant_a: CombatantResult
    combatant_b: CombatantResult
    referee_verdict: str
    battle_time: str

class SavedAppRecord(BaseModel):
    id: str
    title: str
    prompt: str
    full_html: str
    score: float
    created_at: str
