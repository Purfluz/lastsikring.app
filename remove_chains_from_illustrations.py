# -*- coding: utf-8 -*-

# 1. Update generate_svgs.py
with open('generate_svgs.py', 'r', encoding='utf-8') as f:
    svg_py = f.read()

svg_py = svg_py.replace('3. DIREKTE DIAGONALSURRING (Kæder i kryds)', '3. DIREKTE DIAGONALSURRING (Surring i kryds)')
svg_py = svg_py.replace('LC = 4.000 daN kæder (Grade 80)', 'LC = 4.000 daN (Direkte surring)')
svg_py = svg_py.replace('<!-- Krydsende kæder / diagonaler -->', '<!-- Krydsende surringer / diagonaler -->')
svg_py = svg_py.replace('<!-- Kæde 1: Fra venstre gods-øje til højre lad-øje -->', '<!-- Part 1: Fra venstre gods-øje til højre lad-øje -->')
svg_py = svg_py.replace('<!-- Kæde 2: Fra højre gods-øje til venstre lad-øje -->', '<!-- Part 2: Fra højre gods-øje til venstre lad-øje -->')
svg_py = svg_py.replace('<!-- Kædestrammer (Bjørneklo) -->', '<!-- Spænder / strammer -->')
svg_py = svg_py.replace(
    '💡 Virkemåde: 4 kæder i kryds optager kræfter direkte i kædens trækstyrke (LC) – uafhængigt af friktion',
    '💡 Virkemåde: 4 direkte surringer i kryds optager kræfter direkte i surringens trækstyrke (LC) – uafhængigt af friktion'
)

with open('generate_svgs.py', 'w', encoding='utf-8') as f:
    f.write(svg_py)
print("Updated generate_svgs.py")

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Section 4 method title & help text
html = html.replace('<!-- Direkte surring / Diagonalsurring (Kæder eller kraftige bånd) -->', '<!-- Direkte surring / Diagonalsurring -->')
html = html.replace('<span>Direkte surring / Diagonalsurring (Kæder / kraftige bånd)</span>', '<span>Direkte surring / Diagonalsurring</span>')
html = html.replace('Anvendes typisk med 4 kæder i kryds/diagonal', 'Anvendes typisk med 4 surringer i kryds/diagonal')

# Modal SVG & texts
html = html.replace('3. Direkte Diagonalsurring (Kæder eller stropper i kryds)', '3. Direkte Diagonalsurring (Surring i kryds)')
html = html.replace('Nøglekraft: LC (Kæder/Bånd)', 'Nøglekraft: LC (Surringskapacitet)')
html = html.replace('3. DIREKTE DIAGONALSURRING (Kæder i kryds)', '3. DIREKTE DIAGONALSURRING (Surring i kryds)')
html = html.replace('LC = 4.000 daN kæder (Grade 80)', 'LC = 4.000 daN (Direkte surring)')
html = html.replace('<!-- Krydsende kæder / diagonaler -->', '<!-- Krydsende surringer / diagonaler -->')
html = html.replace('<!-- Kæde 1: Fra venstre gods-øje til højre lad-øje -->', '<!-- Part 1: Fra venstre gods-øje til højre lad-øje -->')
html = html.replace('<!-- Kæde 2: Fra højre gods-øje til venstre lad-øje -->', '<!-- Part 2: Fra højre gods-øje til venstre lad-øje -->')
html = html.replace('<!-- Kædestrammer (Bjørneklo) -->', '<!-- Spænder / strammer -->')
html = html.replace(
    '💡 Virkemåde: 4 kæder i kryds optager kræfter direkte i kædens trækstyrke (LC) – uafhængigt af friktion',
    '💡 Virkemåde: 4 direkte surringer i kryds optager kræfter direkte i surringens trækstyrke (LC) – uafhængigt af friktion'
)

# Modal Fact cards
old_fact1 = 'Kæder (Grade 80 / Klasse 8) eller kraftige bånd fastgøres direkte i <strong>godsets egne godkendte surringsøjer/sjækler</strong> og spændes diagonalt ud i ladets surringspunkter. Standardopsætningen er 4 kæder i krydsmønster (2 i hver side).'
new_fact1 = 'Surringsbånd eller surringsmateriel fastgøres direkte i <strong>godsets egne godkendte surringsøjer/sjækler</strong> og spændes diagonalt ud i ladets surringspunkter. Standardopsætningen er 4 direkte surringer i et krydsende mønster (2 i hver retning).'
html = html.replace(old_fact1, new_fact1)

old_fact2 = """Hver kæde yder direkte trækmodstand i sit eget 3D-vektorplan. Når lasten udsættes for g-kræfter, optages kraften direkte i kædernes trækstyrke (\\(LC\\)).<br>
              <strong>Kædestrammer (bjørneklo):</strong> Spændes kun <u>håndfast</u>. Kæder må aldrig overspændes med forlængerrør, da de skal have elastisk elasticitet til dynamiske stød under kørslen."""
new_fact2 = """Hver surring yder direkte trækmodstand i sit eget 3D-vektorplan. Når lasten udsættes for g-kræfter, optages kraften direkte i surringens trækstyrke (\\(LC\\)).<br>
              <strong>Strammer:</strong> Spændes kun <u>håndfast</u>. Surringen må aldrig overspændes med forlængerrør, da den skal bevare sin elastiske eftergivenhed til dynamiske stød under kørslen."""
html = html.replace(old_fact2, new_fact2)

old_fact3 = 'Aflæs <strong>\\(LC\\)</strong> på kædens metalplakette jf. EN 12195-3 (f.eks. \\(LC = 4.000\\text{ daN}\\) for 8 mm, eller \\(6.300\\text{ daN}\\) for 10 mm kæder).'
new_fact3 = 'Aflæs <strong>\\(LC\\) (Lashing Capacity)</strong> på surringens mærkeseddel jf. DS/EN 12195 (f.eks. \\(LC = 2.500\\text{ daN}\\), \\(4.000\\text{ daN}\\) eller \\(5.000\\text{ daN}\\)).'
html = html.replace(old_fact3, new_fact3)

# Tab 4 Matrix
html = html.replace('<span style="font-size:0.75rem; color:var(--text-muted);">(Kæder i kryds)</span>', '<span style="font-size:0.75rem; color:var(--text-muted);">(Diagonalsurring i kryds)</span>')
html = html.replace('<td>Kæder i kryds fastgjort direkte i godsets egne godkendte surringsøjer</td>', '<td>Surringer i kryds fastgjort direkte i godsets egne godkendte surringsøjer</td>')
html = html.replace('Et surringsbånd eller en kæde uden læselig mærkeseddel med angivelse af \\(S_{TF}\\) eller \\(LC\\) jf. DS/EN 12195-2/3 er <u>lovmæssigt kasseret</u>', 'Et surringsbånd uden læselig mærkeseddel med angivelse af \\(S_{TF}\\) eller \\(LC\\) jf. DS/EN 12195-2 er <u>lovmæssigt kasseret</u>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html")

# 3. Update js/app.js
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

app_js = app_js.replace(
    'direct: "3. Direkte Diagonalsurring: Kæder eller stropper i kryds der holder lasten i alle 3 retninger"',
    'direct: "3. Direkte Diagonalsurring: Surringer i kryds der holder lasten i alle 3 retninger"'
)

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)
print("Updated js/app.js")
