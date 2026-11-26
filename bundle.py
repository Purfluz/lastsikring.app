import re

c = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\constants.js', encoding='utf-8').read().replace('export const ', 'const ')
t = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\tables.js', encoding='utf-8').read().replace('export const ', 'const ')
e = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\engine.js', encoding='utf-8').read().replace('export class ', 'class ')
e = re.sub(r'import\s+.*?;\s*', '', e)

r = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\report.js', encoding='utf-8').read().replace('export function ', 'function ')
r = re.sub(r'import\s+.*?;\s*', '', r)

a = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.js', encoding='utf-8').read()
a = re.sub(r'import\s+.*?;\s*', '', a)

bundle = f'''/**
 * Lastsikring Pro – Bundled Script
 * Fungerer både over http:// og direkte som file:// uden CORS-begrænsninger.
 */
{c}
{t}
{e}
{r}
{a}
'''

open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.bundle.js', 'w', encoding='utf-8').write(bundle)
print('Generated js/app.bundle.js, length:', len(bundle))
