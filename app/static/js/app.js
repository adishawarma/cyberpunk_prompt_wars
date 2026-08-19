/**
 * PROMPT WARS - Global App Controller & Router
 */

document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initPowerupLab();
    loadLeaderboard();
});

// Tab Navigation Manager
function initNavigation() {
    const navButtons = document.querySelectorAll('.nav-btn');
    const tabViews = document.querySelectorAll('.tab-view');

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');

            navButtons.forEach(b => b.classList.remove('active'));
            tabViews.forEach(view => view.classList.remove('active'));

            btn.classList.add('active');
            const targetView = document.getElementById(`view-${targetTab}`);
            if (targetView) targetView.classList.add('active');
        });
    });
}

// Toast Notifications
function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;

    let icon = 'fa-info-circle';
    if (type === 'success') icon = 'fa-circle-check';
    if (type === 'error') icon = 'fa-triangle-exclamation';

    toast.innerHTML = `<i class="fa-solid ${icon}"></i> <span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        setTimeout(() => toast.remove(), 300);
    }, 3500);
}

// Power-Up Lab Logic
function initPowerupLab() {
    const runBtn = document.getElementById('runOptimizeBtn');
    if (!runBtn) return;

    runBtn.addEventListener('click', async () => {
        const promptInput = document.getElementById('optInputPrompt').value.trim();
        if (!promptInput) {
            showToast('Please enter a prompt to optimize', 'error');
            return;
        }

        try {
            runBtn.disabled = true;
            runBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Optimizing...';

            const res = await fetch('/api/optimize', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    prompt: promptInput,
                    powerup_types: ["design_system", "micro_animations", "anti_mvp", "interactivity"]
                })
            });

            const data = await res.json();
            document.getElementById('optOutputPrompt').value = data.optimized_prompt;
            document.getElementById('optPowerLevel').textContent = `POWER LEVEL: ${data.estimated_power_level}`;
            showToast('Prompt supercharged with Antigravity Power-Ups!', 'success');
        } catch (err) {
            showToast('Failed to optimize prompt: ' + err.message, 'error');
        } finally {
            runBtn.disabled = false;
            runBtn.innerHTML = '<i class="fa-solid fa-bolt"></i> OPTIMIZE PROMPT';
        }
    });
}

function copyOptimizedPrompt() {
    const text = document.getElementById('optOutputPrompt').value;
    if (!text) return;
    navigator.clipboard.writeText(text);
    showToast('Copied optimized prompt to clipboard!', 'success');
}

function sendOptimizedToStudio() {
    const text = document.getElementById('optOutputPrompt').value;
    if (!text) return;
    document.getElementById('studioPrompt').value = text;
    // Switch tab to studio
    document.querySelector('.nav-btn[data-tab="studio"]').click();
    showToast('Transferred prompt to Antigravity Studio!', 'success');
}

// Leaderboard loader
async function loadLeaderboard() {
    const tbody = document.getElementById('leaderboardBody');
    if (!tbody) return;

    try {
        const res = await fetch('/api/leaderboard');
        const data = await res.json();

        tbody.innerHTML = '';
        data.forEach((item, idx) => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td class="rank-badge">#${idx + 1}</td>
                <td><strong style="color:#fff">${item.author}</strong></td>
                <td><span style="color:var(--neon-cyan); font-weight:600">${item.app_title}</span></td>
                <td style="max-width:320px; font-size:0.8rem; color:var(--text-secondary); white-space:nowrap; overflow:hidden; text-overflow:ellipsis">${item.prompt}</td>
                <td class="score-value">${item.score} pts</td>
                <td><span class="tag-badge">${item.badge}</span></td>
                <td><button class="btn btn-sm btn-secondary" onclick="tryLeaderboardPrompt('${escapeHtml(item.prompt)}')">Try Prompt</button></td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error('Failed to load leaderboard', err);
    }
}

function tryLeaderboardPrompt(promptText) {
    document.getElementById('studioPrompt').value = promptText;
    document.querySelector('.nav-btn[data-tab="studio"]').click();
    showToast('Prompt loaded into Studio!', 'success');
}

function escapeHtml(str) {
    return str.replace(/'/g, "\\'").replace(/"/g, '&quot;');
}
