import subprocess
import json
import time

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
html_path = r'C:\Users\helle\.gemini\antigravity\scratch\surringsapp\index.html'

cmd = [
    edge_path,
    '--headless',
    '--disable-gpu',
    '--dump-dom',
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
print("DOM output length:", len(res.stdout))
if "LASTSIKRING" in res.stdout:
    print("App loaded and calculated successfully!")
else:
    print("Warning: Did not find LASTSIKRING in DOM output.")

if res.stderr:
    print("Stderr:", res.stderr[:500])
