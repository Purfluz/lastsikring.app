import re

app_code = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.bundle.js', encoding='utf-8').read()
html_code = open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html', encoding='utf-8').read()

input_ids = re.findall(r'id:\s*[\'"]([^\'"]+)[\'"]', app_code)
missing = []
for el_id in sorted(set(input_ids)):
    if f'id="{el_id}"' not in html_code:
        # Check if it is a deficiency checklist ID like "10.1.1" which gets prefixed "check_10.1.1"
        if not (el_id.startswith("10.") or el_id.startswith("20.")):
            missing.append(el_id)

print(f"Total input IDs checked: {len(input_ids)}")
if missing:
    print(f"Missing input IDs: {missing}")
else:
    print("All input IDs are present in index.html!")
