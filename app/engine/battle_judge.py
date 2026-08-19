import uuid
import datetime
from typing import Dict, Any, Tuple
from app.models.schemas import BattleResult, CombatantResult, ScoreBreakdown
from app.engine.prompt_synthesizer import PromptSynthesizerEngine

class BattleJudgeEngine:
    """
    Antigravity AI Referee & Battle Evaluator
    Renders both combatant prompts, synthesizes their apps, evaluates 5 key metrics,
    and provides a detailed verdict and winner.
    """

    def __init__(self):
        self.synthesizer = PromptSynthesizerEngine()

    def evaluate_battle(
        self,
        prompt_a: str,
        prompt_b: str,
        name_a: str = "Challenger Alpha",
        name_b: str = "Challenger Beta",
        theme: str = "cyberpunk"
    ) -> BattleResult:
        battle_id = f"battle_{uuid.uuid4().hex[:8]}"

        # Synthesize apps for both combatants
        app_a = self.synthesizer.synthesize_app(prompt_a, theme=theme)
        app_b = self.synthesizer.synthesize_app(prompt_b, theme=theme)

        # Score combatants
        score_a, breakdown_a, commentary_a = self._score_combatant(prompt_a, app_a)
        score_b, breakdown_b, commentary_b = self._score_combatant(prompt_b, app_b)

        # Determine winner & verdict
        if abs(score_a - score_b) < 0.8:
            winner = "DRAW"
            verdict = f"A fiercely contested prompt duel! Both combatants displayed remarkable mastery. Score tie at {score_a} pts vs {score_b} pts."
        elif score_a > score_b:
            winner = "A"
            verdict = f"VICTORY for {name_a}! Superior prompt specificity, UI polish, and functional richness clinched the win with {score_a} pts (vs {score_b} pts)."
        else:
            winner = "B"
            verdict = f"VICTORY for {name_b}! Outstanding aesthetic composition and interactive feature set won the judge with {score_b} pts (vs {score_a} pts)."

        combatant_a = CombatantResult(
            name=name_a,
            prompt=prompt_a,
            app=app_a,
            total_score=score_a,
            breakdown=breakdown_a,
            judge_commentary=commentary_a
        )

        combatant_b = CombatantResult(
            name=name_b,
            prompt=prompt_b,
            app=app_b,
            total_score=score_b,
            breakdown=breakdown_b,
            judge_commentary=commentary_b
        )

        battle_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return BattleResult(
            battle_id=battle_id,
            winner=winner,
            combatant_a=combatant_a,
            combatant_b=combatant_b,
            referee_verdict=verdict,
            battle_time=battle_time
        )

    def _score_combatant(self, prompt: str, app: Any) -> Tuple[float, ScoreBreakdown, str]:
        p_lower = prompt.lower()
        words = prompt.split()
        word_count = len(words)

        # 1. Design Aesthetics (0-100)
        aesthetics = 80.0
        if any(w in p_lower for w in ["glow", "glassmorphism", "neon", "cyberpunk", "holographic", "gradient", "dark"]):
            aesthetics += 12.0
        if any(w in p_lower for w in ["minimal", "clean", "sleek"]):
            aesthetics += 5.0

        # 2. Functionality & Feature Richness (0-100)
        functionality = 75.0
        if any(w in p_lower for w in ["interactive", "button", "slider", "canvas", "audio", "kanban", "graph", "real-time"]):
            functionality += 15.0
        if word_count > 15:
            functionality += min(8.0, (word_count - 15) * 0.4)

        # 3. Code Cleanliness & Structure (0-100)
        code_cleanliness = 85.0
        if len(app.css_code) > 200: code_cleanliness += 5.0
        if len(app.js_code) > 200: code_cleanliness += 5.0

        # 4. Prompt Efficiency (Conciseness vs Impact) (0-100)
        # Optimal prompt length around 15-40 words
        efficiency = 90.0
        if word_count < 5:
            efficiency -= 15.0 # too brief
        elif word_count > 60:
            efficiency -= 10.0 # overly verbose

        # 5. Innovation & Novelty (0-100)
        innovation = 78.0
        if any(w in p_lower for w in ["quantum", "synth", "dodger", "arcade", "holo", "neural", "pulse"]):
            innovation += 14.0

        # Clamp metrics to max 99.0
        aesthetics = min(99.0, round(aesthetics, 1))
        functionality = min(99.0, round(functionality, 1))
        code_cleanliness = min(99.0, round(code_cleanliness, 1))
        efficiency = min(99.0, round(efficiency, 1))
        innovation = min(99.0, round(innovation, 1))

        breakdown = ScoreBreakdown(
            design_aesthetics=aesthetics,
            functionality_richness=functionality,
            code_cleanliness=code_cleanliness,
            prompt_efficiency=efficiency,
            innovation=innovation
        )

        total_score = round(
            (aesthetics * 0.25) +
            (functionality * 0.25) +
            (code_cleanliness * 0.20) +
            (efficiency * 0.15) +
            (innovation * 0.15), 1
        )

        commentary = f"High design scores ({aesthetics}) with robust functional execution ({functionality}). Prompt efficiency rated at {efficiency}."

        return total_score, breakdown, commentary
