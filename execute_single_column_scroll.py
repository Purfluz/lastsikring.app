# -*- coding: utf-8 -*-
import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace start of calculator tab
old_tab_start = """    <section id="tab-calculator" class="tab-content active">
      <div class="grid-2col">
        <!-- VENSTRE KOLONNE: INDTASTNING -->
        <div>
          <!-- LASTENS DATA -->"""

new_tab_start = """    <section id="tab-calculator" class="tab-content active">
      <div class="calculator-flow grid-2col">
        <!-- LASTENS DATA -->"""

assert old_tab_start in html, "Could not find old_tab_start in index.html"
html = html.replace(old_tab_start, new_tab_start, 1)

# Replace middle boundary between inputs and result box
old_middle = """              <div class="help-text">
                EN 12195-1 Kapitel 5.5.4 & Tillæg 2 (Side 82). Anvendes typisk med 4 kæder i kryds/diagonal (2 virksomme i hver retning).
              </div>
            </div>
          </div>
        </div>

        <!-- HØJRE KOLONNE: RESULTAT & VURDERING -->
        <div>
          <!-- RESULTATSTATUS -->
          <div id="statusBox" class="status-card approved">"""

new_middle = """              <div class="help-text">
                EN 12195-1 Kapitel 5.5.4 & Tillæg 2 (Side 82). Anvendes typisk med 4 kæder i kryds/diagonal (2 virksomme i hver retning).
              </div>
            </div>
          </div>

        <!-- 5. SAMLET RESULTAT, GODKENDELSE & VURDERING -->
        <div id="resultSectionBox" class="result-section">
          <div class="card-header" style="padding:0 0 var(--space-2) 0; margin-bottom:var(--space-2); border-bottom:none;">
            <div class="card-title" style="font-size:1.15rem;">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                <polyline points="22 4 12 14.01 9 11.01"></polyline>
              </svg>
              5. Samlet Resultat &amp; Vurdering
            </div>
          </div>

          <!-- RESULTATSTATUS -->
          <div id="statusBox" class="status-card approved">"""

assert old_middle in html, "Could not find old_middle in index.html"
html = html.replace(old_middle, new_middle, 1)

# Add shortcut link in Section 4 header to jump down to result
old_sec4_btn = """              <button type="button" class="btn btn-secondary" id="btnOpenLashingGuide" style="min-height:36px; padding:0.35rem 0.85rem; font-size:0.88rem; font-weight:700; color:var(--primary); border-color:var(--primary); display:inline-flex; align-items:center; gap:0.4rem;" title="Vis illustrationer og forklaring af de 3 surringstyper jf. DS/EN 12195-1">
                🖼️ Vis illustrationer af typerne
              </button>"""

new_sec4_btn = """              <div style="display:flex; align-items:center; gap:var(--space-2);">
                <a href="#resultSectionBox" class="btn btn-secondary" style="min-height:36px; padding:0.35rem 0.75rem; font-size:0.85rem; font-weight:600; color:var(--text-muted); text-decoration:none; display:inline-flex; align-items:center; gap:0.3rem;" title="Hop direkte ned til det samlede resultat">
                  ↓ Til resultat
                </a>
                <button type="button" class="btn btn-secondary" id="btnOpenLashingGuide" style="min-height:36px; padding:0.35rem 0.85rem; font-size:0.88rem; font-weight:700; color:var(--primary); border-color:var(--primary); display:inline-flex; align-items:center; gap:0.4rem;" title="Vis illustrationer og forklaring af de 3 surringstyper jf. DS/EN 12195-1">
                  🖼️ Vis illustrationer af typerne
                </button>
              </div>"""

if old_sec4_btn in html:
    html = html.replace(old_sec4_btn, new_sec4_btn, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html to single-column layout!")

# 2. Update css/styles.css
with open('css/styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

old_grid_css = """.grid-2col {
  display: grid;
  grid-template-columns: 1fr;
  gap: var(--space-6);
}

@media (min-width: 1024px) {
  .grid-2col {
    grid-template-columns: 1.15fr 0.85fr;
    align-items: start;
  }
}"""

new_grid_css = """.calculator-flow,
.grid-2col {
  display: flex;
  flex-direction: column;
  max-width: 900px;
  width: 100%;
  margin: 0 auto;
  gap: var(--space-4);
}

.result-section {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  width: 100%;
  margin-top: var(--space-3);
}"""

assert old_grid_css in css, "Could not find old_grid_css in css/styles.css"
css = css.replace(old_grid_css, new_grid_css, 1)

with open('css/styles.css', 'w', encoding='utf-8') as f:
    f.write(css)
print("Updated css/styles.css layout to single-column scroll!")
