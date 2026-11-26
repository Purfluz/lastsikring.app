import re

with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html', encoding='utf-8') as f:
    html = f.read()

# Verify new buttons exist in index.html
expected_ids = [
    'btnQuickAddGrime', 'btnQuickAdd2Grime', 'btnQuickResetGrime',
    'btnQuickAddOver', 'btnQuickAdd2Over', 'btnQuickResetOver',
    'springCount', 'springCheck', 'springStatusBadge', 'springSectionBox',
    'overTopCount', 'overTopCheck', 'overTopStatusBadge', 'overTopSectionBox'
]

missing = [x for x in expected_ids if f'id="{x}"' not in html]
if missing:
    print("ERROR: Missing IDs in index.html:", missing)
else:
    print("SUCCESS: All stepper and quick-action buttons are present in index.html!")

# Verify app.bundle.js contains the handlers
with open(r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\js\app.bundle.js', encoding='utf-8') as f:
    bundle = f.read()

bundle_ids = ['btnQuickAddGrime', 'btnQuickAdd2Grime', 'btnQuickResetGrime', 'setSpring', 'setOverTop']
missing_b = [x for x in bundle_ids if x not in bundle]
if missing_b:
    print("ERROR: Missing handlers in bundle:", missing_b)
else:
    print("SUCCESS: All sync and click handlers are present in app.bundle.js!")
