import subprocess

edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
html = r'file:///C:/Users/helle/.gemini/antigravity/scratch/surringsapp/index.html'

cmd = [
    edge,
    '--headless=new',
    '--virtual-time-budget=2000',
    '--dump-dom',
    html
]

try:
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', timeout=5)
    print("Edge headless returned code:", p.returncode)
    # Check if calculation occurred in DOM
    if 'valFwdTotal' in p.stdout:
        idx = p.stdout.find('valFwdTotal')
        print("DOM around valFwdTotal:")
        print(p.stdout[idx:idx+300])
except subprocess.TimeoutExpired:
    print("Edge timed out after 5s")
