# -*- coding: utf-8 -*-
import re
from generate_svgs import svg_overtop, svg_spring, svg_direct

# 1. Update css/styles.css
css_addition = """
/* ==========================================================================
   MODAL: PÆDAGOGISK GUIDE OVER DE 3 SURRINGSTYPER (DS/EN 12195-1)
   ========================================================================== */
.lashing-guide-tabs {
  display: flex;
  background: var(--bg-card-subtle);
  padding: 4px;
  border-radius: var(--radius-md);
  margin: var(--space-3) var(--space-5) 0 var(--space-5);
  gap: 4px;
  border: 1px solid var(--border-color);
  flex-wrap: wrap;
}

.lashing-guide-tab {
  flex: 1 1 calc(25% - 4px);
  min-width: 125px;
  padding: 8px 10px;
  font-size: 0.84rem;
  font-weight: 700;
  border-radius: calc(var(--radius-md) - 3px);
  border: none;
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  transition: all var(--transition-fast);
  text-align: center;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  user-select: none;
  min-height: 38px;
}

.lashing-guide-tab:hover {
  color: var(--text-main);
  background: rgba(0, 0, 0, 0.04);
}

.lashing-guide-tab.active {
  background: var(--primary);
  color: #ffffff;
  box-shadow: 0 2px 6px rgba(0, 122, 255, 0.3);
}

.lashing-pane {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.lashing-info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--space-3);
  margin-top: var(--space-2);
}

.lashing-fact-card {
  background: var(--bg-card-subtle);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-4);
  font-size: 0.86rem;
  line-height: 1.55;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.lashing-fact-card.highlight {
  border-color: rgba(16, 185, 129, 0.4);
  background: rgba(16, 185, 129, 0.04);
}

.lashing-fact-card.warning {
  border-color: rgba(245, 158, 11, 0.4);
  background: rgba(245, 158, 11, 0.04);
}

.lashing-fact-title {
  font-weight: 800;
  font-size: 0.90rem;
  display: flex;
  align-items: center;
  gap: 6px;
  color: var(--text-main);
}

.lashing-matrix-table-wrap {
  width: 100%;
  overflow-x: auto;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-color);
  background: var(--bg-card);
}

.lashing-matrix-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.84rem;
  text-align: left;
}

.lashing-matrix-table th {
  background: var(--bg-card-subtle);
  padding: 10px 12px;
  font-weight: 800;
  color: var(--text-main);
  border-bottom: 2px solid var(--border-color);
  white-space: nowrap;
}

.lashing-matrix-table td {
  padding: 10px 12px;
  border-bottom: 1px solid var(--border-color);
  vertical-align: top;
  line-height: 1.45;
}

.lashing-matrix-table tr:last-child td {
  border-bottom: none;
}
"""

with open('css/styles.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

if '.lashing-guide-tabs' not in css_content:
    css_content += css_addition
    with open('css/styles.css', 'w', encoding='utf-8') as f:
        f.write(css_content)
    print("Updated css/styles.css")
else:
    print("css/styles.css already has lashing guide styles")

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Section 4 card header button
old_sec4_hdr = """            <div class="card-header">
              <div class="card-title">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10"></circle>
                  <polyline points="12 6 12 12 16 14"></polyline>
                </svg>
                4. Surringsmetoder & Udstyr
              </div>
            </div>"""

new_sec4_hdr = """            <div class="card-header" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:var(--space-2);">
              <div class="card-title">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10"></circle>
                  <polyline points="12 6 12 12 16 14"></polyline>
                </svg>
                4. Surringsmetoder & Udstyr
              </div>
              <button type="button" class="btn btn-secondary" id="btnOpenLashingGuide" style="min-height:36px; padding:0.35rem 0.85rem; font-size:0.88rem; font-weight:700; color:var(--primary); border-color:var(--primary); display:inline-flex; align-items:center; gap:0.4rem;" title="Vis illustrationer og forklaring af de 3 surringstyper jf. DS/EN 12195-1">
                🖼️ Vis illustrationer af typerne
              </button>
            </div>"""

if old_sec4_hdr in html:
    html = html.replace(old_sec4_hdr, new_sec4_hdr, 1)
    print("Added btnOpenLashingGuide to Section 4 header in index.html")

# In overTopSectionBox method header
old_overtop_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenInclinometerOverTopHeader" data-incline-target="overTopAlpha" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;" title="Mål vinkel α med telefonens vaterpas">
                    🧭 Mål med vaterpas
                  </button>
                  <span id="overTopStatusBadge" class="badge badge-minor" style="font-weight:700;">Aktiv (2 stk)</span>"""

new_overtop_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenInclinometerOverTopHeader" data-incline-target="overTopAlpha" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;" title="Mål vinkel α med telefonens vaterpas">
                    🧭 Mål med vaterpas
                  </button>
                  <button type="button" class="btn btn-secondary" data-lashing-guide-open="overtop" style="min-height:36px; padding:0.32rem 0.65rem; font-size:0.85rem; border-color:var(--border-color); color:var(--text-main); font-weight:600; display:inline-flex; align-items:center; gap:0.3rem;" title="Se pædagogisk illustration af overfaldssurring">
                    🖼️ Se type
                  </button>
                  <span id="overTopStatusBadge" class="badge badge-minor" style="font-weight:700;">Aktiv (2 stk)</span>"""

if old_overtop_hdr in html:
    html = html.replace(old_overtop_hdr, new_overtop_hdr, 1)
    print("Added Se type button to overTopSectionBox")

# In springSectionBox method header
old_spring_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenAngleGuide" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;">
                    📐 Sådan måles vinklerne (Vis guide)
                  </button>
                  <span id="springStatusBadge" class="badge" style="background:rgba(100,116,139,0.2); color:var(--text-dim);">Inaktiv (0 stk)</span>"""

new_spring_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenAngleGuide" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;">
                    📐 Sådan måles vinklerne (Vis guide)
                  </button>
                  <button type="button" class="btn btn-secondary" data-lashing-guide-open="spring" style="min-height:36px; padding:0.32rem 0.65rem; font-size:0.85rem; border-color:var(--border-color); color:var(--text-main); font-weight:600; display:inline-flex; align-items:center; gap:0.3rem;" title="Se pædagogisk illustration af grimesurring">
                    🖼️ Se type
                  </button>
                  <span id="springStatusBadge" class="badge" style="background:rgba(100,116,139,0.2); color:var(--text-dim);">Inaktiv (0 stk)</span>"""

if old_spring_hdr in html:
    html = html.replace(old_spring_hdr, new_spring_hdr, 1)
    print("Added Se type button to springSectionBox")

# In directSectionBox method header
old_direct_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenDirectGuide" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;">
                    📐 Sådan måles vinklerne (Vis guide)
                  </button>
                  <span id="directStatusBadge" class="badge" style="background:rgba(100,116,139,0.2); color:var(--text-dim);">Inaktiv (0 stk)</span>"""

new_direct_hdr = """                  <button type="button" class="btn btn-secondary" id="btnOpenDirectGuide" style="min-height:36px; padding:0.32rem 0.75rem; font-size:0.88rem; border-color:var(--border-focus); color:var(--primary); font-weight:700; display:inline-flex; align-items:center; gap:0.35rem;">
                    📐 Sådan måles vinklerne (Vis guide)
                  </button>
                  <button type="button" class="btn btn-secondary" data-lashing-guide-open="direct" style="min-height:36px; padding:0.32rem 0.65rem; font-size:0.85rem; border-color:var(--border-color); color:var(--text-main); font-weight:600; display:inline-flex; align-items:center; gap:0.3rem;" title="Se pædagogisk illustration af direkte diagonalsurring">
                    🖼️ Se type
                  </button>
                  <span id="directStatusBadge" class="badge" style="background:rgba(100,116,139,0.2); color:var(--text-dim);">Inaktiv (0 stk)</span>"""

if old_direct_hdr in html:
    html = html.replace(old_direct_hdr, new_direct_hdr, 1)
    print("Added Se type button to directSectionBox")

# Add handbook card in tab-tables
old_tab_tables_start = """    <!-- TAB 3: OPSLAGSVÆRK & TABELLER (TILLÆG 2 & 3) -->
    <!-- ========================================== -->
    <section id="tab-tables" class="tab-content">"""

new_tab_tables_card = """    <!-- TAB 3: OPSLAGSVÆRK & TABELLER (TILLÆG 2 & 3) -->
    <!-- ========================================== -->
    <section id="tab-tables" class="tab-content">

      <!-- INTRO CARD: DE 3 SURRINGSMETODER & ILLUSTRATIONER -->
      <div class="card">
        <div class="card-header" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:var(--space-2);">
          <div class="card-title">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect>
              <line x1="8" y1="21" x2="16" y2="21"></line>
              <line x1="12" y1="17" x2="12" y2="21"></line>
            </svg>
            De 3 grundlæggende surringsmetoder (DS/EN 12195-1)
          </div>
          <button type="button" class="btn btn-secondary" id="btnOpenLashingGuideFromHandbook" style="min-height:36px; padding:0.35rem 0.85rem; font-size:0.88rem; font-weight:700; color:var(--primary); border-color:var(--primary); display:inline-flex; align-items:center; gap:0.4rem;">
            🖼️ Vis pædagogiske illustrationer
          </button>
        </div>
        <div style="font-size:0.86rem; color:var(--text-muted); line-height:1.6;">
          For chauffører og lagerpersonale er det afgørende at forstå forskellen på de tre godkendte surringsprincipper. Klik på knappen ovenfor for at se detaljerede illustrationer, virkemåde og krav for henholdsvis <strong>Overfaldssurring</strong> (\(S_{TF}\)), <strong>Grimesurring</strong> (\(LC\)) og <strong>Direkte diagonalsurring</strong> (\(LC\)).
        </div>
      </div>"""

if old_tab_tables_start in html and 'btnOpenLashingGuideFromHandbook' not in html:
    html = html.replace(old_tab_tables_start, new_tab_tables_card, 1)
    print("Added lashing guide intro card to tab-tables")

# Construct the full modal HTML
modal_html = f"""
  <!-- ======================================================== -->
  <!-- MODAL: PÆDAGOGISK GUIDE OVER SURRINGSTYPER (FOR UERFARNE) -->
  <!-- ======================================================== -->
  <div id="lashingTypesModal" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="lashingModalTitle" aria-hidden="true">
    <div class="modal-dialog" style="max-width:820px;">
      <div class="modal-header">
        <div class="modal-title-group">
          <h3 id="lashingModalTitle" style="display:flex; align-items:center; gap:0.5rem;">
            <span>🖼️</span> Guide: De 3 Surringsmetoder &amp; Principper
          </h3>
          <p id="lashingModalSubtitle">1. Overfaldssurring: Klemkraft (S_TF) presser lasten ned og øger ladbundens friktion</p>
        </div>
        <button type="button" class="modal-close-btn" id="btnCloseLashingModal" aria-label="Luk vejledning">&times;</button>
      </div>

      <!-- Segmenterede faner -->
      <div class="lashing-guide-tabs" id="lashingGuideTabs">
        <button type="button" class="lashing-guide-tab active" data-lashing-type="overtop">1. Overfaldssurring</button>
        <button type="button" class="lashing-guide-tab" data-lashing-type="spring">2. Grimesurring</button>
        <button type="button" class="lashing-guide-tab" data-lashing-type="direct">3. Direkte Diagonalsurring</button>
        <button type="button" class="lashing-guide-tab" data-lashing-type="matrix">📊 Sammenligning &amp; Guide</button>
      </div>

      <div class="modal-body" style="padding:var(--space-4) var(--space-5); gap:var(--space-4);">
        <!-- Fane 1: Overfaldssurring -->
        <div class="lashing-pane" id="paneOverTop">
          <div class="guide-card-header">
            <div class="guide-card-title">
              <span style="color:#10b981; font-size:1.15rem; font-weight:800;">1.</span> Overfaldssurring (Friktionssurring over toppen)
            </div>
            <div class="guide-badge-box">
              <span class="badge badge-warning" style="font-weight:700;">Nøglekraft: S_TF (Klemkraft)</span>
              <span class="badge badge-minor" style="font-weight:700;">Vinkel: α ≥ 30°</span>
            </div>
          </div>

          <div class="guide-svg-wrap">
            {svg_overtop}
          </div>

          <div class="lashing-info-grid">
            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>💡</span> Hvad er princippet?
              </div>
              Et surringsbånd spændes <strong>henover toppen</strong> af godset fra den ene side af ladet til den anden. Skralden strammes med normeret håndkraft (\\(S_{{HF}} = 50\\text{{ daN}}\\)), hvilket opbygger en nedadrettet klemkraft (\\(F_T = S_{{TF}} \\cdot 2 \\cdot \\sin\\alpha\\)).
            </div>

            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>⚙️</span> Hvordan holder det lasten?
              </div>
              <strong>Det er friktionen i ladbunden, der holder lasten!</strong> Båndet klemmer godset hårdt ned mod ladet. Denne ekstra klemkraft forøger friktionen mod ladbunden, så lasten ikke glider i sving eller ved opbremsning. <em>Brug altid skridsikre gummimåtter (\\(\\mu = 0,6\\)) – det halverer antallet af nødvendige bånd!</em>
            </div>

            <div class="lashing-fact-card warning">
              <div class="lashing-fact-title">
                <span>🏷️</span> Hvilken værdi på mærkesedlen bruges?
              </div>
              Kig udelukkende efter <strong>\\(S_{{TF}}\\) (Standard Tension Force)</strong> – typisk 350–500 daN på en 50 mm skralde.<br>
              <strong style="color:var(--danger);">⛔ Klassisk begynderfejl:</strong> Tro <u>aldrig</u>, at et bånd med "LC = 2.500 daN" kan holde 2,5 tons ved overfaldssurring! Det er kun skraldens klemkraft (\\(S_{{TF}}\\) på f.eks. 400 daN), der virker.
            </div>

            <div class="lashing-fact-card">
              <div class="lashing-fact-title">
                <span>🛡️</span> Hvilke retninger sikres?
              </div>
              Sikrer mod glidning <strong>til siderne (0,5g)</strong> og <strong>bagud (0,5g)</strong> samt <strong>fremad (0,8g)</strong> ved god friktion.<br>
              <strong>Vælte- og tipsikring:</strong> Hvert bånd over toppen yder et aktivt returmoment, der forhindrer højt eller smalt gods i at vælte i sving.<br>
              <strong>Huskeregel mod vibration:</strong> Mindst 1 surring pr. 4 tons ikkeblokeret last for at undgå at godset vandrer på grund af rystelser.
            </div>
          </div>
        </div>

        <!-- Fane 2: Grimesurring -->
        <div class="lashing-pane" id="paneSpring" style="display:none;">
          <div class="guide-card-header">
            <div class="guide-card-title">
              <span style="color:#10b981; font-size:1.15rem; font-weight:800;">2.</span> Fjederbelastet surring fremad (Grimesurring / Loop)
            </div>
            <div class="guide-badge-box">
              <span class="badge badge-success" style="font-weight:700;">Nøglekraft: LC (Trækstyrke)</span>
              <span class="badge badge-minor" style="font-weight:700;">Vinkel: α ≤ 45°, β ≤ 45°</span>
            </div>
          </div>

          <div class="guide-svg-wrap">
            {svg_spring}
          </div>

          <div class="lashing-info-grid">
            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>💡</span> Hvad er princippet?
              </div>
              Båndet monteres som en »grime« eller hestetømme: Det fastgøres i surringspunkter <strong>bagved</strong> godset, føres skråt fremad og lægges rundt om godsets forreste øverste hjørne (beskyttet af tømmer eller en europalle), og tilbage til den anden side.
            </div>

            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>⚙️</span> Hvordan holder det lasten?
              </div>
              Grimesurringen virker som en <strong>direkte fysisk stopfjeder</strong>. Ved kraftig katastrofeopbremsning (\\(0,8g\\)) vil lasten forsøge at glide fremad, hvorved båndet straks strækkes elastisk og bremser lasten direkte med sin tilladte trækstyrke (\\(LC\\)). Da båndet går rundt om godset (2 parter), modstår 1 grime ofte 7–10 tons last alene!
            </div>

            <div class="lashing-fact-card warning">
              <div class="lashing-fact-title">
                <span>🏷️</span> Hvilken værdi på mærkesedlen bruges?
              </div>
              Her aflæses båndets <strong>\\(LC\\) (Lashing Capacity)</strong> i lige træk – typisk 2.000 daN eller 2.500 daN (ikke \\(S_{{TF}}\\)).<br>
              Formlen i DS/EN 12195-1 (ligning 35) udnytter: \\(2 \\cdot LC \\cdot \\cos\\alpha \\cdot \\cos\\beta\\) + friktionsbidrag.
            </div>

            <div class="lashing-fact-card">
              <div class="lashing-fact-title">
                <span>⚠️</span> Hvilke retninger sikres (og hvilke gør IKKE)?
              </div>
              <strong>Sikrer KUN fremad (\\(0,8g\\))!</strong><br>
              <strong style="color:var(--danger);">⛔ Vigtig faldgrube for uerfarne:</strong> En grime foran forhindrer <u>ikke</u> godset i at glide sidelæns i rundkørsler (\\(0,5g\\)) eller i at tippe bagover! En grime skal derfor <em>altid kombineres</em> med mindst 1–2 overfaldssurringer over toppen eller fast sideblokering.
            </div>
          </div>
        </div>

        <!-- Fane 3: Direkte Diagonalsurring -->
        <div class="lashing-pane" id="paneDirect" style="display:none;">
          <div class="guide-card-header">
            <div class="guide-card-title">
              <span style="color:#10b981; font-size:1.15rem; font-weight:800;">3.</span> Direkte Diagonalsurring (Kæder eller stropper i kryds)
            </div>
            <div class="guide-badge-box">
              <span class="badge badge-info" style="font-weight:700;">Nøglekraft: LC (Kæder/Bånd)</span>
              <span class="badge badge-minor" style="font-weight:700;">Dækker: Frem, Sider &amp; Bagud</span>
            </div>
          </div>

          <div class="guide-svg-wrap">
            {svg_direct}
          </div>

          <div class="lashing-info-grid">
            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>💡</span> Hvad er princippet?
              </div>
              Kæder (Grade 80 / Klasse 8) eller kraftige bånd fastgøres direkte i <strong>godsets egne godkendte surringsøjer/sjækler</strong> og spændes diagonalt ud i ladets surringspunkter. Standardopsætningen er 4 kæder i krydsmønster (2 i hver side).
            </div>

            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>⚙️</span> Hvordan holder det lasten?
              </div>
              Hver kæde yder direkte trækmodstand i sit eget 3D-vektorplan. Når lasten udsættes for g-kræfter, optages kraften direkte i kædernes trækstyrke (\\(LC\\)).<br>
              <strong>Kædestrammer (bjørneklo):</strong> Spændes kun <u>håndfast</u>. Kæder må aldrig overspændes med forlængerrør, da de skal have elastisk elasticitet til dynamiske stød under kørslen.
            </div>

            <div class="lashing-fact-card">
              <div class="lashing-fact-title">
                <span>🏷️</span> Hvilken værdi på mærket bruges?
              </div>
              Aflæs <strong>\\(LC\\)</strong> på kædens metalplakette jf. EN 12195-3 (f.eks. \\(LC = 4.000\\text{{ daN}}\\) for 8 mm, eller \\(6.300\\text{{ daN}}\\) for 10 mm kæder).
            </div>

            <div class="lashing-fact-card highlight">
              <div class="lashing-fact-title">
                <span>🛡️</span> Hvilke retninger sikres?
              </div>
              <strong>Sikrer i alle tre retninger samtidigt:</strong><br>
              • Fremad (\\(0,8g\\) ved katastrofeopbremsning)<br>
              • Til begge sider (\\(0,5g\\) i sving)<br>
              • Bagud (\\(0,5g\\) ved acceleration og igangsætning)<br>
              Uundværlig til entreprenørmaskiner, traktorer, store stålkonstruktioner og uhåndterligt tungt materiel.
            </div>
          </div>
        </div>

        <!-- Fane 4: Sammenligningsmatrix -->
        <div class="lashing-pane" id="paneMatrix" style="display:none;">
          <div class="guide-card-header">
            <div class="guide-card-title">
              <span style="color:#38bdf8; font-size:1.15rem; font-weight:800;">📊</span> Samlet Sammenligning &amp; Beslutningsguide
            </div>
            <span class="badge badge-minor" style="font-weight:700;">Hurtigguide for uerfarne</span>
          </div>

          <div class="lashing-matrix-table-wrap">
            <table class="lashing-matrix-table">
              <thead>
                <tr>
                  <th>Surringsmetode</th>
                  <th>Princip</th>
                  <th>Nøglekraft på mærkat</th>
                  <th>Sikrer mod</th>
                  <th>Bedst egnet til</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>
                    <strong style="color:var(--text-main);">1. Overfaldssurring</strong><br>
                    <span style="font-size:0.75rem; color:var(--text-muted);">(Surring over toppen)</span>
                  </td>
                  <td>Presser lasten hårdt ned mod ladet og øger ladbundens friktion (\\(\\mu\\))</td>
                  <td><span class="badge badge-warning" style="font-weight:800;">S_TF</span><br><small>350–500 daN</small></td>
                  <td>Sider (0,5g), Bagud (0,5g), Tipning samt Fremad</td>
                  <td>Kasser, pallegods, sække og almindeligt stykgods på friktionsunderlag</td>
                </tr>
                <tr>
                  <td>
                    <strong style="color:var(--text-main);">2. Grimesurring</strong><br>
                    <span style="font-size:0.75rem; color:var(--text-muted);">(Fjederbelastet fremad)</span>
                  </td>
                  <td>Fungerer som en direkte stopfjeder foran godsets forreste hjørne</td>
                  <td><span class="badge badge-success" style="font-weight:800;">LC</span><br><small>2.000–2.500 daN</small></td>
                  <td><strong>Kun Fremad (0,8g)</strong><br><small style="color:var(--danger);">(kræver overfald til siderne!)</small></td>
                  <td>Tungt gods, maskindele og paller uden forsmæksblokering</td>
                </tr>
                <tr>
                  <td>
                    <strong style="color:var(--text-main);">3. Direkte Diagonalsurring</strong><br>
                    <span style="font-size:0.75rem; color:var(--text-muted);">(Kæder i kryds)</span>
                  </td>
                  <td>Kæder i kryds fastgjort direkte i godsets egne godkendte surringsøjer</td>
                  <td><span class="badge badge-info" style="font-weight:800;">LC</span><br><small>4.000–10.000 daN</small></td>
                  <td><strong>Alle 3 retninger samtidigt:</strong><br>Fremad, begge sider og bagud</td>
                  <td>Entreprenørmateriel, gravemaskiner, stålspær og meget tungt gods</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div style="background:var(--bg-card-subtle); border:1px solid var(--border-color); border-radius:var(--radius-md); padding:var(--space-3) var(--space-4);">
            <div style="font-weight:800; font-size:0.92rem; margin-bottom:var(--space-2); color:var(--text-main); display:flex; align-items:center; gap:0.4rem;">
              <span>⭐</span> De 3 gyldne tommelfingerregler for sikker lastsikring
            </div>
            <ol style="margin:0; padding-left:1.3rem; font-size:0.86rem; line-height:1.6; color:var(--text-muted);">
              <li><strong>Brug altid friktionsmåtter (\\(\\mu = 0,6\\)):</strong> Rene skridsikre måtter under lasten bærer hele 60% af lastens vægt mod udskridning. Det sparer tid, slid og halverer antallet af nødvendige surringer!</li>
              <li><strong>Kombinér metoderne klogt:</strong> En enkelt grimesurring foran tager let 8–10 tons fremadrettet katastrofeopbremsning, mens 2 overfaldssurringer over toppen holder lasten stabil mod sving og tipning.</li>
              <li><strong>Tjek altid mærkesedlen:</strong> Et surringsbånd eller en kæde uden læselig mærkeseddel med angivelse af \\(S_{{TF}}\\) eller \\(LC\\) jf. DS/EN 12195-2/3 er <u>lovmæssigt kasseret</u> og må ikke anvendes.</li>
            </ol>
          </div>
        </div>
      </div>

      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" id="btnCloseLashingModalFooter">Luk vejledning</button>
      </div>
    </div>
  </div>
"""

# Insert modal before imageLightboxModal
target_lightbox = '  <!-- LIGHTBOX MODAL: FORSTØRRET BILLEDEVISNING  -->'
if target_lightbox in html and 'id="lashingTypesModal"' not in html:
    html = html.replace(target_lightbox, modal_html + "\n  " + target_lightbox, 1)
    print("Inserted lashingTypesModal before imageLightboxModal in index.html")
elif 'id="lashingTypesModal"' not in html:
    # alternate insertion before closing body
    html = html.replace('</body>', modal_html + "\n</body>", 1)
    print("Inserted lashingTypesModal before </body> in index.html")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html")

# 3. Update js/app.js
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Add initLashingTypesModal call in DOMContentLoaded
old_dom_content = """  initGrimeModal();
  initDirectModal();
  initImageLightbox();"""

new_dom_content = """  initGrimeModal();
  initDirectModal();
  initLashingTypesModal();
  initImageLightbox();"""

if old_dom_content in app_js and 'initLashingTypesModal()' not in app_js:
    app_js = app_js.replace(old_dom_content, new_dom_content, 1)
    print("Added initLashingTypesModal() call in DOMContentLoaded")

# Add function initLashingTypesModal()
lashing_types_js = """
// ==========================================================================
// MODAL: VISUEL GUIDE OVER DE 3 SURRINGSTYPER (FOR UERFARNE)
// ==========================================================================
function initLashingTypesModal() {
  const modal = document.getElementById("lashingTypesModal");
  if (!modal) return;

  const btnOpen = document.getElementById("btnOpenLashingGuide");
  const btnOpenHandbook = document.getElementById("btnOpenLashingGuideFromHandbook");
  const btnClose = document.getElementById("btnCloseLashingModal");
  const btnCloseFooter = document.getElementById("btnCloseLashingModalFooter");
  const inlineOpenButtons = document.querySelectorAll("[data-lashing-guide-open]");
  const tabButtons = modal.querySelectorAll("[data-lashing-type]");
  const panes = {
    overtop: document.getElementById("paneOverTop"),
    spring: document.getElementById("paneSpring"),
    direct: document.getElementById("paneDirect"),
    matrix: document.getElementById("paneMatrix")
  };
  const modalSubtitle = document.getElementById("lashingModalSubtitle");

  const subtitles = {
    overtop: "1. Overfaldssurring: Klemkraft (S_TF) presser lasten ned og øger ladbundens friktion",
    spring: "2. Grimesurring: Fysisk stopfjeder (LC) der bremser lasten mod 0,8g katastrofeopbremsning",
    direct: "3. Direkte Diagonalsurring: Kæder eller stropper i kryds der holder lasten i alle 3 retninger",
    matrix: "Beslutningsguide: Sammenlign principper, mærkesedler og anvendelser"
  };

  function switchTab(type) {
    const activeType = panes[type] ? type : "overtop";
    tabButtons.forEach(btn => {
      btn.classList.toggle("active", btn.getAttribute("data-lashing-type") === activeType);
    });
    Object.keys(panes).forEach(k => {
      if (panes[k]) {
        panes[k].style.display = k === activeType ? "flex" : "none";
      }
    });
    if (modalSubtitle && subtitles[activeType]) {
      modalSubtitle.textContent = subtitles[activeType];
    }
  }

  function openModal(defaultTab) {
    modal.classList.add("active");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    if (defaultTab) {
      switchTab(defaultTab);
    }
  }

  function closeModal() {
    modal.classList.remove("active");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  if (btnOpen) {
    btnOpen.addEventListener("click", () => openModal("overtop"));
  }
  if (btnOpenHandbook) {
    btnOpenHandbook.addEventListener("click", () => openModal("matrix"));
  }
  if (btnClose) {
    btnClose.addEventListener("click", closeModal);
  }
  if (btnCloseFooter) {
    btnCloseFooter.addEventListener("click", closeModal);
  }

  inlineOpenButtons.forEach(btn => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const targetTab = btn.getAttribute("data-lashing-guide-open") || "overtop";
      openModal(targetTab);
    });
  });

  tabButtons.forEach(btn => {
    btn.addEventListener("click", () => {
      switchTab(btn.getAttribute("data-lashing-type"));
    });
  });

  modal.addEventListener("click", (e) => {
    if (e.target === modal) closeModal();
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && modal.classList.contains("active")) {
      closeModal();
    }
  });
}
"""

if 'function initLashingTypesModal()' not in app_js:
    # Place it before initImageLightbox or at end
    target_fn = '// MODAL: BILLEDE-LIGHTBOX'
    if target_fn in app_js:
        app_js = app_js.replace(target_fn, lashing_types_js + "\n" + target_fn, 1)
    else:
        app_js += lashing_types_js
    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(app_js)
    print("Added initLashingTypesModal() to js/app.js")

print("All updates prepared!")
