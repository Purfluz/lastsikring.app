import re

with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.js', encoding='utf-8') as f:
    js = f.read()

with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html', encoding='utf-8') as f:
    html = f.read()

get_ids = re.findall(r'document\.getElementById\(["\']([^"\']+)["\']\)', js)
missing = set()
for gid in get_ids:
    if f'id="{gid}"' not in html:
        missing.add(gid)

print('IDs in getElementById that are missing in index.html:', missing)
