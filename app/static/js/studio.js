/**
 * PROMPT WARS - Antigravity Studio Workbench
 */

let currentAppResult = null;

document.addEventListener('DOMContentLoaded', () => {
    initStudioWorkbench();
    initStudioTabs();
});

function initStudioTabs() {
    const tabButtons = document.querySelectorAll('.preview-tabs .tab-btn');
    const tabContents = document.querySelectorAll('.studio-tab-content');

    tabButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const target = btn.getAttribute('data-tab');

            tabButtons.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));

            btn.classList.add('active');
            if (target === 'preview') document.getElementById('studioTabPreview').classList.add('active');
            if (target === 'code-html') document.getElementById('studioTabCodeHtml').classList.add('active');
            if (target === 'code-css') document.getElementById('studioTabCodeCss').classList.add('active');
            if (target === 'code-js') document.getElementById('studioTabCodeJs').classList.add('active');
        });
    });
}

function initStudioWorkbench() {
    const generateBtn = document.getElementById('generateStudioAppBtn');
    const downloadBtn = document.getElementById('downloadAppBtn');

    if (generateBtn) {
        generateBtn.addEventListener('click', async () => {
            const prompt = document.getElementById('studioPrompt').value.trim();
            const theme = document.getElementById('studioTheme').value;

            const powerups = [];
            document.querySelectorAll('.powerup-checkboxes input:checked').forEach(cb => {
                powerups.push(cb.value);
            });

            if (!prompt) {
                showToast('Please enter an app prompt directive!', 'error');
                return;
            }

            try {
                generateBtn.disabled = true;
                generateBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> SYNTHESIZING APP...';
                showToast('Synthesizing dynamic web application...', 'info');

                const res = await fetch('/api/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ prompt, theme, powerups })
                });

                currentAppResult = await res.json();

                // Update Studio Preview & Code tabs
                const iframe = document.getElementById('studioIframe');
                iframe.srcdoc = currentAppResult.full_html;

                document.getElementById('codeHtmlView').textContent = currentAppResult.html_code;
                document.getElementById('codeCssView').textContent = currentAppResult.css_code;
                document.getElementById('codeJsView').textContent = currentAppResult.js_code;

                showToast(`App '${currentAppResult.title}' synthesized successfully!`, 'success');
            } catch (err) {
                showToast('App synthesis failed: ' + err.message, 'error');
            } finally {
                generateBtn.disabled = false;
                generateBtn.innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> SYNTHESIZE APP';
            }
        });
    }

    if (downloadBtn) {
        downloadBtn.addEventListener('click', () => {
            if (!currentAppResult) {
                showToast('No synthesized app available to export!', 'error');
                return;
            }

            const blob = new Blob([currentAppResult.full_html], { type: 'text/html' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${currentAppResult.title.toLowerCase().replace(/\s+/g, '_')}.html`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);

            showToast('Exported standalone HTML project!', 'success');
        });
    }
}
