/**
 * PROMPT WARS - 1v1 Battle Arena Controller
 */

document.addEventListener('DOMContentLoaded', () => {
    initArenaPresets();
    initBattleDuel();
    initWordCounters();
});

function initWordCounters() {
    const pA = document.getElementById('promptA');
    const pB = document.getElementById('promptB');

    if (pA) {
        pA.addEventListener('input', () => {
            const count = pA.value.trim().split(/\s+/).filter(Boolean).length;
            document.getElementById('countA').textContent = `${count} words`;
        });
    }
    if (pB) {
        pB.addEventListener('input', () => {
            const count = pB.value.trim().split(/\s+/).filter(Boolean).length;
            document.getElementById('countB').textContent = `${count} words`;
        });
    }
}

async function initArenaPresets() {
    const container = document.getElementById('presetsContainer');
    if (!container) return;

    try {
        const res = await fetch('/api/presets');
        const presets = await res.json();

        container.innerHTML = '';
        presets.forEach(p => {
            const chip = document.createElement('div');
            chip.className = 'preset-chip';
            chip.innerHTML = `
                <h4><i class="fa-solid fa-bolt"></i> ${p.title}</h4>
                <p>${p.description}</p>
            `;
            chip.addEventListener('click', () => {
                document.getElementById('promptA').value = p.description;
                document.getElementById('promptB').value = `Create an alternative high-tech ${p.category} with interactive sliders and real-time state feedback`;
                document.getElementById('countA').textContent = `${p.description.split(' ').length} words`;
                showToast(`Loaded Preset: ${p.title}`, 'info');
            });
            container.appendChild(chip);
        });
    } catch (err) {
        console.error('Failed to load presets', err);
    }
}

function initBattleDuel() {
    const fightBtn = document.getElementById('startBattleBtn');
    if (!fightBtn) return;

    fightBtn.addEventListener('click', async () => {
        const promptA = document.getElementById('promptA').value.trim();
        const promptB = document.getElementById('promptB').value.trim();
        const nameA = document.getElementById('combatantAName').value.trim() || 'Challenger Alpha';
        const nameB = document.getElementById('combatantBName').value.trim() || 'Challenger Beta';

        if (!promptA || !promptB) {
            showToast('Both combatant prompts are required for a duel!', 'error');
            return;
        }

        try {
            fightBtn.disabled = true;
            fightBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> GENERATING APPS...';
            showToast('Synthesizing combatant apps & executing AI evaluation...', 'info');

            const res = await fetch('/api/battle', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    prompt_a: promptA,
                    prompt_b: promptB,
                    combatant_a_name: nameA,
                    combatant_b_name: nameB,
                    theme: 'cyberpunk'
                })
            });

            const data = await res.json();
            displayBattleResults(data);
            showToast('Battle duel complete! Referee verdict published.', 'success');
        } catch (err) {
            showToast('Battle failed: ' + err.message, 'error');
        } finally {
            fightBtn.disabled = false;
            fightBtn.innerHTML = '<i class="fa-solid fa-swords"></i> EXECUTE DUEL';
        }
    });
}

function displayBattleResults(result) {
    const resultsSection = document.getElementById('battleResultsSection');
    resultsSection.classList.remove('hidden');

    // Referee verdict
    const winnerBadge = document.getElementById('winnerBadge');
    if (result.winner === 'A') {
        winnerBadge.textContent = `VICTORY FOR ${result.combatant_a.name.toUpperCase()}`;
        winnerBadge.style.background = 'var(--neon-cyan)';
    } else if (result.winner === 'B') {
        winnerBadge.textContent = `VICTORY FOR ${result.combatant_b.name.toUpperCase()}`;
        winnerBadge.style.background = 'var(--neon-magenta)';
    } else {
        winnerBadge.textContent = 'DRAW DUEL';
        winnerBadge.style.background = 'var(--neon-purple)';
    }
    document.getElementById('refereeVerdictText').textContent = result.referee_verdict;

    // Combatant A preview & score
    document.getElementById('titleA').textContent = `${result.combatant_a.name}: ${result.combatant_a.app.title}`;
    document.getElementById('scorePillA').textContent = `${result.combatant_a.total_score} PTS`;
    const iframeA = document.getElementById('iframeA');
    iframeA.srcdoc = result.combatant_a.app.full_html;
    renderBreakdown('breakdownA', result.combatant_a.breakdown, 'var(--neon-cyan)');

    // Combatant B preview & score
    document.getElementById('titleB').textContent = `${result.combatant_b.name}: ${result.combatant_b.app.title}`;
    document.getElementById('scorePillB').textContent = `${result.combatant_b.total_score} PTS`;
    const iframeB = document.getElementById('iframeB');
    iframeB.srcdoc = result.combatant_b.app.full_html;
    renderBreakdown('breakdownB', result.combatant_b.breakdown, 'var(--neon-magenta)');

    resultsSection.scrollIntoView({ behavior: 'smooth' });
}

function renderBreakdown(elementId, breakdown, color) {
    const container = document.getElementById(elementId);
    if (!container) return;

    const metrics = [
        { label: 'UI Aesthetics', value: breakdown.design_aesthetics },
        { label: 'Functionality', value: breakdown.functionality_richness },
        { label: 'Code Quality', value: breakdown.code_cleanliness },
        { label: 'Prompt Efficiency', value: breakdown.prompt_efficiency },
        { label: 'Innovation', value: breakdown.innovation }
    ];

    container.innerHTML = `
        <div style="margin-top: 1rem; padding-top: 0.8rem; border-top: 1px solid var(--border-color);">
            <div style="font-size:0.75rem; font-family:var(--font-heading); color:var(--text-muted); margin-bottom:0.5rem;">AI SCORE TELEMETRY</div>
            ${metrics.map(m => `
                <div style="margin-bottom:0.4rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.75rem;">
                        <span>${m.label}</span>
                        <span style="color:${color}; font-weight:700;">${m.value}</span>
                    </div>
                    <div style="background:rgba(255,255,255,0.1); height:4px; border-radius:2px; overflow:hidden; margin-top:2px;">
                        <div style="width:${m.value}%; height:100%; background:${color};"></div>
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

async function applyPowerupToPrompt(target) {
    const textarea = document.getElementById(`prompt${target}`);
    const prompt = textarea.value.trim();
    if (!prompt) return;

    try {
        const res = await fetch('/api/optimize', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ prompt, powerup_types: ["design_system", "micro_animations", "interactivity"] })
        });
        const data = await res.json();
        textarea.value = data.optimized_prompt;
        document.getElementById(`count${target}`).textContent = `${data.optimized_prompt.split(' ').length} words`;
        showToast(`Power-Up Applied to Combatant ${target}!`, 'success');
    } catch (err) {
        showToast('Powerup error', 'error');
    }
}
