from typing import List
from app.models.schemas import OptimizedPromptResult

class PromptOptimizerEngine:
    """
    Antigravity Prompt Enhancer & Power-Up System
    Transforms basic prompts into ultra-detailed, high-performance prompts that produce 
    world-class web apps & interactive tools.
    """

    POWERUP_TEMPLATES = {
        "design_system": "with a futuristic glassmorphic dark theme, neon glowing accents (#00ffcc and #ff0055), elegant Google Orbitron typography, and polished rounded card containers",
        "micro_animations": "featuring smooth CSS hover transitions, animated metric counters, glowing pulse indicators, and interactive micro-feedback on buttons",
        "anti_mvp": "including real-time status telemetry, a dynamic log console, customizable options, clean grid layout, and a status badge indicator",
        "interactivity": "with stateful user controls, live input event handling, visualizer canvas or animated graph output, and instant reset actions"
    }

    def optimize_prompt(self, prompt: str, powerup_types: List[str] = None) -> OptimizedPromptResult:
        if not powerup_types:
            powerup_types = ["design_system", "micro_animations", "anti_mvp", "interactivity"]

        original = prompt.strip()
        additions = []

        for p_type in powerup_types:
            if p_type in self.POWERUP_TEMPLATES:
                additions.append(self.POWERUP_TEMPLATES[p_type])

        enhancements_text = ", ".join(additions)
        optimized = f"Create a full-featured web application for: '{original}'. Build it {enhancements_text}. Ensure complete responsive single-page HTML, CSS, and JS code."

        power_level = 50 + (len(original.split()) * 2) + (len(additions) * 12)
        power_level = min(99, power_level)

        recommended_tags = ["Antigravity-Enhanced", "Cyberpunk UI", "Interactive App"]

        return OptimizedPromptResult(
            original_prompt=original,
            optimized_prompt=optimized,
            enhancements_added=powerup_types,
            estimated_power_level=power_level,
            recommended_tags=recommended_tags
        )
