# -*- coding: utf-8 -*-

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Clean up StF and LC in the handbook intro card
html = html.replace('<strong>Overfaldssurring</strong> (\\(StF\\)), <strong>Grimesurring</strong> (\\(LC\\)) og <strong>Direkte diagonalsurring</strong> (\\(LC\\))',
                    '<strong>Overfaldssurring</strong> (StF), <strong>Grimesurring</strong> (LC) og <strong>Direkte diagonalsurring</strong> (LC)')

# Clean up in modal
html = html.replace('(\\(\\mu = 0,6\\))', '(μ = 0,6)')
html = html.replace('<strong>\\(StF\\) (Standard Tension Force)</strong>', '<strong>StF (Standard Tension Force)</strong>')
html = html.replace('(\\(StF\\) på f.eks. 400 daN)', '(StF på f.eks. 400 daN)')
html = html.replace('(\\(\\text{StF}\\) på f.eks. 400 daN)', '(StF på f.eks. 400 daN)')
html = html.replace('(\\(0,8g\\))', '(0,8g)')
html = html.replace('(\\(0,5g\\))', '(0,5g)')
html = html.replace('(\\(LC\\))', '(LC)')
html = html.replace('<strong>\\(LC\\) (Lashing Capacity)</strong>', '<strong>LC (Lashing Capacity)</strong>')
html = html.replace('(ikke \\(StF\\))', '(ikke StF)')
html = html.replace('(ikke \\(\\text{StF}\\))', '(ikke StF)')
html = html.replace('• Fremad (\\(0,8g\\) ved katastrofeopbremsning)', '• Fremad (0,8g ved katastrofeopbremsning)')
html = html.replace('• Til begge sider (\\(0,5g\\) i sving)', '• Til begge sider (0,5g i sving)')
html = html.replace('• Bagud (\\(0,5g\\) ved acceleration og igangsætning)', '• Bagud (0,5g ved acceleration og igangsætning)')
html = html.replace('jf. DS/EN 12195 (f.eks. \\(LC = 2.500\\text{ daN}\\), \\(4.000\\text{ daN}\\) eller \\(5.000\\text{ daN}\\))',
                    'jf. DS/EN 12195 (f.eks. LC = 2.500 daN, 4.000 daN eller 5.000 daN)')
html = html.replace('friktion (\\(\\mu\\))', 'friktion (μ)')
html = html.replace('angivelse af \\(StF\\) eller \\(LC\\)', 'angivelse af StF eller LC')

# Any other raw StF formatting in the modal:
html = html.replace('\\(StF\\)', 'StF')
html = html.replace('\\(\\text{StF}\\)', 'StF')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html cleaned up successfully!")
