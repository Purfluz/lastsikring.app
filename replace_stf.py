# -*- coding: utf-8 -*-

# 1. Update generate_svgs.py
with open('generate_svgs.py', 'r', encoding='utf-8') as f:
    svg_py = f.read()

svg_py = svg_py.replace('>S_TF<', '>StF<')
svg_py = svg_py.replace('Klemkraft F_T (S_TF)', 'Klemkraft F_T (StF)')

with open('generate_svgs.py', 'w', encoding='utf-8') as f:
    f.write(svg_py)
print("Updated generate_svgs.py")

# 2. Update js/app.js
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

app_js = app_js.replace(
    'overtop: "1. Overfaldssurring: Klemkraft (S_TF) presser lasten ned og øger ladbundens friktion"',
    'overtop: "1. Overfaldssurring: Klemkraft (StF) presser lasten ned og øger ladbundens friktion"'
)

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)
print("Updated js/app.js")

# 3. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Handbook intro card
html = html.replace('<strong>Overfaldssurring</strong> (\\(S_{TF}\\))', '<strong>Overfaldssurring</strong> (\\(StF\\))')

# Modal elements
html = html.replace('1. Overfaldssurring: Klemkraft (S_TF) presser lasten ned og øger ladbundens friktion', '1. Overfaldssurring: Klemkraft (StF) presser lasten ned og øger ladbundens friktion')
html = html.replace('Nøglekraft: S_TF (Klemkraft)', 'Nøglekraft: StF (Klemkraft)')
html = html.replace('>S_TF<', '>StF<')
html = html.replace('Klemkraft F_T (S_TF)', 'Klemkraft F_T (StF)')
html = html.replace('\\(F_T = S_{TF} \\cdot 2 \\cdot \\sin\\alpha\\)', '\\(F_T = StF \\cdot 2 \\cdot \\sin\\alpha\\)')
html = html.replace('<strong>\\(S_{TF}\\) (Standard Tension Force)</strong>', '<strong>\\(StF\\) (Standard Tension Force)</strong>')
html = html.replace('(\\(\\text{StF}\\) på f.eks. 400 daN)', '(\\(\\text{StF}\\) på f.eks. 400 daN)')
html = html.replace('(\\(S_{TF}\\) på f.eks. 400 daN)', '(\\(StF\\) på f.eks. 400 daN)')
html = html.replace('(ikke \\(S_{TF}\\))', '(ikke \\(StF\\))')
html = html.replace('>S_TF</span>', '>StF</span>')
html = html.replace('angivelse af \\(S_{TF}\\) eller \\(LC\\)', 'angivelse af \\(StF\\) eller \\(LC\\)')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html with StF in illustrations!")
