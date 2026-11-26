import re

app_code = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.bundle.js', encoding='utf-8').read()
html_code = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html', encoding='utf-8').read()

ids_in_app = set(re.findall(r'getElementById\([\'"]([^\'"]+)[\'"]\)', app_code))
missing = []
for el_id in sorted(ids_in_app):
    if f'id="{el_id}"' not in html_code:
        missing.append(el_id)

print(f"Total IDs checked: {len(ids_in_app)}")
if missing:
    print(f"Missing IDs: {missing}")
else:
    print("All IDs are present in index.html!")
