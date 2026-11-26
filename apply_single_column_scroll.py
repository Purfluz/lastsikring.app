# -*- coding: utf-8 -*-
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's locate the boundary
start_marker = '<div class="grid-2col">'
print("Found start_marker:", start_marker in html)

middle_marker = '<!-- HØJRE KOLONNE: RESULTAT & VURDERING -->'
print("Found middle_marker:", middle_marker in html)
