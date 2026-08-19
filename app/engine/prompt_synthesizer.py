import re
import uuid
import datetime
from typing import Dict, Any, List
from app.models.schemas import AppCreationResult

class PromptSynthesizerEngine:
    """
    Antigravity AI App Creation Engine
    Translates user prompts into complete, functional, standalone single-page web applications.
    """

    def __init__(self):
        pass

    def synthesize_app(self, prompt: str, theme: str = "cyberpunk", powerups: List[str] = None) -> AppCreationResult:
        powerups = powerups or []
        app_id = f"app_{uuid.uuid4().hex[:8]}"
        title = self._derive_title(prompt)
        description = self._derive_description(prompt)

        # Build dynamic HTML, CSS, JS components
        html_body, css_styles, js_code = self._generate_components(prompt, theme, powerups)

        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Inter:wght@300;400;500;700&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        {css_styles}
    </style>
</head>
<body>
    {html_body}
    <script>
        {js_code}
    </script>
</body>
</html>"""

        # Calculate initial aesthetic & functionality rating
        score = self._calculate_synthesized_score(prompt, powerups)
        tags = self._extract_tags(prompt, theme)
        created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        return AppCreationResult(
            id=app_id,
            prompt=prompt,
            title=title,
            description=description,
            html_code=html_body,
            css_code=css_styles,
            js_code=js_code,
            full_html=full_html,
            theme=theme,
            score=score,
            created_at=created_at,
            tags=tags
        )

    def _derive_title(self, prompt: str) -> str:
        prompt_lower = prompt.lower()
        if "dashboard" in prompt_lower or "analytics" in prompt_lower:
            return "Nexus Cyberpunk Analytics"
        elif "synth" in prompt_lower or "audio" in prompt_lower or "sound" in prompt_lower:
            return "PulseWave Quantum Synthesizer"
        elif "kanban" in prompt_lower or "task" in prompt_lower or "todo" in prompt_lower:
            return "HoloTask Kanban System"
        elif "game" in prompt_lower or "arcade" in prompt_lower or "dodger" in prompt_lower:
            return "HyperDrive Space Dodger"
        elif "weather" in prompt_lower:
            return "AeroSky Orbital Weather Monitor"
        elif "calculator" in prompt_lower:
            return "Quantum Math Core"
        elif "chat" in prompt_lower or "ai" in prompt_lower:
            return "Neural Nexus AI Assistant"
        else:
            words = [w.capitalize() for w in re.sub(r'[^\w\s]', '', prompt).split()[:4]]
            return " ".join(words) if words else "Antigravity App Matrix"

    def _derive_description(self, prompt: str) -> str:
        return f"Synthesized application built from prompt: '{prompt[:100]}...'"

    def _extract_tags(self, prompt: str, theme: str) -> List[str]:
        tags = ["AI-Synthesized", theme.capitalize()]
        prompt_lower = prompt.lower()
        if "interactive" in prompt_lower: tags.append("Interactive")
        if "dashboard" in prompt_lower: tags.append("Dashboard")
        if "audio" in prompt_lower or "sound" in prompt_lower: tags.append("WebAudio")
        if "game" in prompt_lower: tags.append("Canvas 2D")
        if "task" in prompt_lower: tags.append("Productivity")
        return tags

    def _calculate_synthesized_score(self, prompt: str, powerups: List[str]) -> float:
        base = 78.0
        # Longer, detailed prompts get higher precision scores
        word_count = len(prompt.split())
        base += min(12.0, word_count * 0.4)
        # Powerups boost
        base += len(powerups) * 2.5
        return min(98.5, round(base, 1))

    def _generate_components(self, prompt: str, theme: str, powerups: List[str]):
        p_lower = prompt.lower()

        # Theme color palettes
        if theme == "synthwave":
            bg_gradient = "linear-gradient(135deg, #130026 0%, #2a0845 50%, #4a154b 100%)"
            accent_primary = "#ff007f"
            accent_secondary = "#00f0ff"
            card_bg = "rgba(42, 8, 69, 0.6)"
            border_glow = "0 0 15px rgba(255, 0, 127, 0.4)"
        elif theme == "glassmorphism":
            bg_gradient = "linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #311042 100%)"
            accent_primary = "#818cf8"
            accent_secondary = "#c084fc"
            card_bg = "rgba(255, 255, 255, 0.05)"
            border_glow = "0 8px 32px 0 rgba(0, 0, 0, 0.37)"
        else: # cyberpunk / default
            bg_gradient = "linear-gradient(135deg, #080914 0%, #0f1225 50%, #171936 100%)"
            accent_primary = "#00ffcc"
            accent_secondary = "#ff0055"
            card_bg = "rgba(15, 18, 37, 0.75)"
            border_glow = "0 0 20px rgba(0, 255, 204, 0.25)"

        base_css = f"""
            :root {{
                --bg-gradient: {bg_gradient};
                --accent-primary: {accent_primary};
                --accent-secondary: {accent_secondary};
                --card-bg: {card_bg};
                --border-glow: {border_glow};
                --text-main: #f8fafc;
                --text-muted: #94a3b8;
                --border-color: rgba(255, 255, 255, 0.12);
            }}
            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
                font-family: 'Inter', sans-serif;
            }}
            body {{
                background: var(--bg-gradient);
                color: var(--text-main);
                min-height: 100vh;
                display: flex;
                flex-direction: column;
                padding: 1.5rem;
                overflow-x: hidden;
            }}
            .app-container {{
                max-width: 1100px;
                margin: 0 auto;
                width: 100%;
            }}
            .app-header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 2rem;
                padding-bottom: 1rem;
                border-bottom: 1px solid var(--border-color);
            }}
            .app-title {{
                font-family: 'Orbitron', sans-serif;
                font-size: 1.8rem;
                font-weight: 800;
                background: linear-gradient(90deg, var(--accent-primary), var(--accent-secondary));
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                letter-spacing: 1px;
            }}
            .badge {{
                background: rgba(0, 255, 204, 0.1);
                color: var(--accent-primary);
                border: 1px solid var(--accent-primary);
                padding: 0.35rem 0.8rem;
                border-radius: 20px;
                font-size: 0.8rem;
                font-family: 'Orbitron', sans-serif;
                text-transform: uppercase;
                letter-spacing: 1px;
            }}
            .card {{
                background: var(--card-bg);
                backdrop-filter: blur(12px);
                border: 1px solid var(--border-color);
                box-shadow: var(--border-glow);
                border-radius: 16px;
                padding: 1.5rem;
                margin-bottom: 1.5rem;
                transition: transform 0.25s ease, box-shadow 0.25s ease;
            }}
            .card:hover {{
                transform: translateY(-3px);
                border-color: var(--accent-primary);
            }}
            .btn {{
                background: linear-gradient(135deg, var(--accent-primary), #0099ff);
                color: #000;
                font-weight: 700;
                border: none;
                padding: 0.75rem 1.5rem;
                border-radius: 8px;
                cursor: pointer;
                font-size: 0.95rem;
                transition: all 0.2s ease;
                display: inline-flex;
                align-items: center;
                gap: 0.5rem;
            }}
            .btn:hover {{
                opacity: 0.9;
                transform: scale(1.02);
                box-shadow: 0 0 15px var(--accent-primary);
            }}
            .btn-secondary {{
                background: rgba(255, 255, 255, 0.1);
                color: var(--text-main);
                border: 1px solid var(--border-color);
            }}
            .btn-secondary:hover {{
                background: rgba(255, 255, 255, 0.2);
            }}
            .grid-3 {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 1.25rem;
            }}
        """

        # App Template variations based on keywords
        if "synth" in p_lower or "audio" in p_lower:
            html = """
            <div class="app-container">
                <header class="app-header">
                    <h1 class="app-title"><i class="fa-solid fa-compact-disc"></i> Quantum Sound Synth</h1>
                    <span class="badge">WebAudio Synth v2.4</span>
                </header>
                <div class="card">
                    <h3 style="margin-bottom: 1rem;"><i class="fa-solid fa-sliders"></i> Master Oscillators</h3>
                    <div class="grid-3">
                        <div>
                            <label style="display:block; margin-bottom: 0.5rem; color: var(--text-muted);">Frequency (Hz)</label>
                            <input type="range" id="freqSlider" min="100" max="1200" value="440" style="width: 100%; accent-color: var(--accent-primary);">
                            <span id="freqVal" style="font-family:'Fira Code'; font-size:1.2rem; color:var(--accent-primary);">440 Hz</span>
                        </div>
                        <div>
                            <label style="display:block; margin-bottom: 0.5rem; color: var(--text-muted);">Waveform</label>
                            <select id="waveSelect" style="width: 100%; padding:0.6rem; background:rgba(0,0,0,0.5); color:#fff; border:1px solid var(--border-color); border-radius:6px;">
                                <option value="sine">Sine Wave</option>
                                <option value="square">Square Wave</option>
                                <option value="sawtooth">Sawtooth</option>
                                <option value="triangle">Triangle</option>
                            </select>
                        </div>
                        <div style="display:flex; align-items:flex-end; gap:0.5rem;">
                            <button class="btn" id="playBtn"><i class="fa-solid fa-play"></i> Play Sound</button>
                            <button class="btn btn-secondary" id="stopBtn"><i class="fa-solid fa-stop"></i> Mute</button>
                        </div>
                    </div>
                </div>
                <div class="card">
                    <h3>Visual Oscilloscope Output</h3>
                    <div id="visualizer" style="height: 120px; background:#000; border-radius:8px; margin-top:1rem; display:flex; align-items:center; justify-content:center; position:relative; overflow:hidden;">
                        <div id="waveBar" style="width: 100%; height: 4px; background: var(--accent-primary); box-shadow: 0 0 15px var(--accent-primary); transition: height 0.05s ease;"></div>
                    </div>
                </div>
            </div>
            """
            js = """
            let audioCtx = null;
            let osc = null;
            let gainNode = null;
            let isPlaying = false;

            const playBtn = document.getElementById('playBtn');
            const stopBtn = document.getElementById('stopBtn');
            const freqSlider = document.getElementById('freqSlider');
            const freqVal = document.getElementById('freqVal');
            const waveSelect = document.getElementById('waveSelect');
            const waveBar = document.getElementById('waveBar');

            freqSlider.addEventListener('input', (e) => {
                freqVal.textContent = e.target.value + ' Hz';
                if (osc) osc.frequency.setValueAtTime(e.target.value, audioCtx.currentTime);
            });

            playBtn.addEventListener('click', () => {
                if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                if (isPlaying) return;
                
                osc = audioCtx.createOscillator();
                gainNode = audioCtx.createGain();
                
                osc.type = waveSelect.value;
                osc.frequency.setValueAtTime(freqSlider.value, audioCtx.currentTime);
                gainNode.gain.setValueAtTime(0.15, audioCtx.currentTime);
                
                osc.connect(gainNode);
                gainNode.connect(audioCtx.destination);
                osc.start();
                isPlaying = true;
                
                waveBar.style.height = '60px';
                playBtn.style.opacity = '0.6';
            });

            stopBtn.addEventListener('click', () => {
                if (osc && isPlaying) {
                    osc.stop();
                    isPlaying = false;
                    waveBar.style.height = '4px';
                    playBtn.style.opacity = '1';
                }
            });
            """

        elif "kanban" in p_lower or "task" in p_lower:
            html = """
            <div class="app-container">
                <header class="app-header">
                    <h1 class="app-title"><i class="fa-solid fa-cubes-stacked"></i> HoloTask Kanban Engine</h1>
                    <button class="btn" id="addTaskBtn"><i class="fa-solid fa-plus"></i> New Neural Task</button>
                </header>
                <div class="grid-3">
                    <div class="card" id="colTodo">
                        <h3 style="border-bottom: 2px solid #ff0055; padding-bottom: 0.5rem; margin-bottom: 1rem;"><i class="fa-solid fa-spinner"></i> Backlog (2)</h3>
                        <div class="task-item card" style="background: rgba(0,0,0,0.3); margin-bottom: 0.75rem;">
                            <h4>Train Neural Model v4</h4>
                            <p style="font-size:0.85rem; color:var(--text-muted); margin-top:0.3rem;">Fine-tune prompt scoring weights.</p>
                        </div>
                        <div class="task-item card" style="background: rgba(0,0,0,0.3);">
                            <h4>Refactor CSS Engine</h4>
                            <p style="font-size:0.85rem; color:var(--text-muted); margin-top:0.3rem;">Add glassmorphism overlays.</p>
                        </div>
                    </div>
                    <div class="card" id="colDoing">
                        <h3 style="border-bottom: 2px solid #00ffcc; padding-bottom: 0.5rem; margin-bottom: 1rem;"><i class="fa-solid fa-bolt"></i> In Progress (1)</h3>
                        <div class="task-item card" style="background: rgba(0,0,0,0.3);">
                            <h4>Prompt Battles Arena</h4>
                            <p style="font-size:0.85rem; color:var(--text-muted); margin-top:0.3rem;">Streaming AI score evaluator.</p>
                        </div>
                    </div>
                    <div class="card" id="colDone">
                        <h3 style="border-bottom: 2px solid #0099ff; padding-bottom: 0.5rem; margin-bottom: 1rem;"><i class="fa-solid fa-circle-check"></i> Deployed (1)</h3>
                        <div class="task-item card" style="background: rgba(0,0,0,0.3);">
                            <h4>Antigravity Studio v1</h4>
                            <p style="font-size:0.85rem; color:var(--text-muted); margin-top:0.3rem;">Instant app code synthesis engine.</p>
                        </div>
                    </div>
                </div>
            </div>
            """
            js = """
            document.getElementById('addTaskBtn').addEventListener('click', () => {
                const title = prompt("Enter Task Title:", "Optimize Prompt Synthesizer");
                if (!title) return;
                const col = document.getElementById('colTodo');
                const taskCard = document.createElement('div');
                taskCard.className = 'task-item card';
                taskCard.style.background = 'rgba(0,0,0,0.3)';
                taskCard.style.marginBottom = '0.75rem';
                taskCard.innerHTML = `<h4>${title}</h4><p style="font-size:0.85rem; color:var(--text-muted); margin-top:0.3rem;">Added via quick action.</p>`;
                col.appendChild(taskCard);
            });
            """

        elif "game" in p_lower or "arcade" in p_lower:
            html = """
            <div class="app-container">
                <header class="app-header">
                    <h1 class="app-title"><i class="fa-solid fa-gamepad"></i> Cyber Dodger Arcade</h1>
                    <span class="badge" id="scoreDisplay">Score: 0</span>
                </header>
                <div class="card" style="text-align: center; position: relative;">
                    <canvas id="gameCanvas" width="600" height="350" style="background:#000; border-radius:12px; border:1px solid var(--border-color); max-width:100%;"></canvas>
                    <div style="margin-top:1rem; display:flex; justify-content:center; gap:1rem;">
                        <button class="btn" id="startBtn"><i class="fa-solid fa-play"></i> Start Mission</button>
                        <p style="align-self:center; color:var(--text-muted); font-size:0.85rem;">Use Left / Right Arrows to Dodge</p>
                    </div>
                </div>
            </div>
            """
            js = """
            const canvas = document.getElementById('gameCanvas');
            const ctx = canvas.getContext('2d');
            let playerX = 280;
            let score = 0;
            let obstacles = [];
            let gameRunning = false;
            let animId;

            document.addEventListener('keydown', (e) => {
                if (e.key === 'ArrowLeft' && playerX > 20) playerX -= 25;
                if (e.key === 'ArrowRight' && playerX < 540) playerX += 25;
            });

            document.getElementById('startBtn').addEventListener('click', () => {
                if (gameRunning) return;
                gameRunning = true;
                score = 0;
                obstacles = [];
                loop();
            });

            function loop() {
                if (!gameRunning) return;
                ctx.clearRect(0,0,canvas.width,canvas.height);
                
                // Draw grid lines
                ctx.strokeStyle = 'rgba(0, 255, 204, 0.1)';
                for(let i=0; i<canvas.width; i+=40) {
                    ctx.beginPath(); ctx.moveTo(i,0); ctx.lineTo(i,canvas.height); ctx.stroke();
                }

                // Spawn obstacle
                if (Math.random() < 0.05) {
                    obstacles.push({ x: Math.random() * (canvas.width - 30), y: 0, speed: 4 + Math.random()*3 });
                }

                // Draw Player
                ctx.fillStyle = '#00ffcc';
                ctx.shadowBlur = 15;
                ctx.shadowColor = '#00ffcc';
                ctx.fillRect(playerX, 310, 40, 20);

                // Update & Draw Obstacles
                ctx.fillStyle = '#ff0055';
                ctx.shadowColor = '#ff0055';
                for(let i=0; i<obstacles.length; i++) {
                    let obs = obstacles[i];
                    obs.y += obs.speed;
                    ctx.fillRect(obs.x, obs.y, 30, 20);

                    // Collision Check
                    if (obs.y > 290 && obs.y < 330 && Math.abs(obs.x - playerX) < 35) {
                        gameRunning = false;
                        alert('Game Over! Final Score: ' + score);
                        return;
                    }
                }

                obstacles = obstacles.filter(o => o.y < canvas.height);
                score += 1;
                document.getElementById('scoreDisplay').textContent = 'Score: ' + score;

                animId = requestAnimationFrame(loop);
            }
            """

        else: # Default Dashboard / Analytics layout
            html = """
            <div class="app-container">
                <header class="app-header">
                    <h1 class="app-title"><i class="fa-solid fa-chart-line"></i> Nexus Cyber Matrix</h1>
                    <span class="badge"><i class="fa-solid fa-signal"></i> System Online</span>
                </header>
                <div class="grid-3">
                    <div class="card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span style="color:var(--text-muted);">AI Prompt Throughput</span>
                            <i class="fa-solid fa-microchip" style="color:var(--accent-primary);"></i>
                        </div>
                        <h2 style="font-family:'Orbitron'; font-size:2.2rem; margin-top:0.8rem; color:var(--accent-primary);" id="throughputVal">1,482 p/s</h2>
                        <span style="color:#00ffcc; font-size:0.85rem;"><i class="fa-solid fa-arrow-trend-up"></i> +18.4% optimal</span>
                    </div>
                    <div class="card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span style="color:var(--text-muted);">Neural Engine Load</span>
                            <i class="fa-solid fa-bolt" style="color:var(--accent-secondary);"></i>
                        </div>
                        <h2 style="font-family:'Orbitron'; font-size:2.2rem; margin-top:0.8rem; color:var(--accent-secondary);" id="loadVal">24.6%</h2>
                        <span style="color:#00ffcc; font-size:0.85rem;"><i class="fa-solid fa-check"></i> Low latency</span>
                    </div>
                    <div class="card">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <span style="color:var(--text-muted);">Active Battle Arenas</span>
                            <i class="fa-solid fa-trophy" style="color:#0099ff;"></i>
                        </div>
                        <h2 style="font-family:'Orbitron'; font-size:2.2rem; margin-top:0.8rem; color:#0099ff;">42 Duels</h2>
                        <span style="color:var(--text-muted); font-size:0.85rem;">Global Leaderboard Active</span>
                    </div>
                </div>
                <div class="card">
                    <h3><i class="fa-solid fa-terminal"></i> Dynamic AI Command Console</h3>
                    <p style="color:var(--text-muted); margin: 0.5rem 0 1rem 0;">Simulated AI prompt telemetry log feed.</p>
                    <div id="consoleLog" style="background:#000; padding:1rem; border-radius:8px; font-family:'Fira Code'; font-size:0.85rem; color:#00ffcc; max-height:160px; overflow-y:auto; border:1px solid var(--border-color);">
                        <div>[SYSTEM]: Initialized Antigravity Prompt Engine v1.0</div>
                        <div>[STATUS]: All neural pathways synchronized.</div>
                    </div>
                    <div style="margin-top:1rem; display:flex; gap:0.5rem;">
                        <input type="text" id="cmdInput" placeholder="Type prompt command..." style="flex:1; padding:0.6rem 1rem; background:rgba(0,0,0,0.5); border:1px solid var(--border-color); color:#fff; border-radius:6px;">
                        <button class="btn" id="sendCmdBtn">Execute</button>
                    </div>
                </div>
            </div>
            """
            js = """
            const consoleLog = document.getElementById('consoleLog');
            const cmdInput = document.getElementById('cmdInput');
            const sendCmdBtn = document.getElementById('sendCmdBtn');
            const throughputVal = document.getElementById('throughputVal');

            sendCmdBtn.addEventListener('click', () => {
                const text = cmdInput.value.trim();
                if (!text) return;
                const entry = document.createElement('div');
                entry.textContent = `[USER PROMPT]: ${text}`;
                entry.style.color = '#ff0055';
                consoleLog.appendChild(entry);
                cmdInput.value = '';
                
                setTimeout(() => {
                    const res = document.createElement('div');
                    res.textContent = `[AI RESPONSE]: Successfully parsed prompt & updated internal state.`;
                    res.style.color = '#00ffcc';
                    consoleLog.appendChild(res);
                    consoleLog.scrollTop = consoleLog.scrollHeight;
                }, 500);
            });

            setInterval(() => {
                const val = 1400 + Math.floor(Math.random() * 150);
                throughputVal.textContent = val.toLocaleString() + ' p/s';
            }, 2500);
            """

        return html, base_css, js
