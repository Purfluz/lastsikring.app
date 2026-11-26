import os
import shutil
import zipfile

src_dir = r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp"
dist_dir = r"C:\Users\helle\.gemini\antigravity\scratch\lastsikring-app"
zip_path = r"C:\Users\helle\.gemini\antigravity\scratch\lastsikring-app.zip"

if os.path.exists(dist_dir):
    shutil.rmtree(dist_dir)
os.makedirs(dist_dir)

# Files to copy
single_files = [
    "index.html",
    "manifest.json",
    "sw.js",
    "icon-192.png",
    "icon-512.png",
    "apple-touch-icon.png"
]

for f in single_files:
    shutil.copy(os.path.join(src_dir, f), os.path.join(dist_dir, f))

# Dirs to copy
shutil.copytree(os.path.join(src_dir, "css"), os.path.join(dist_dir, "css"))
shutil.copytree(os.path.join(src_dir, "js"), os.path.join(dist_dir, "js"))
shutil.copytree(os.path.join(src_dir, "assets"), os.path.join(dist_dir, "assets"))

# Add vercel.json
vercel_config = """{
  "cleanUrls": true,
  "trailingSlash": false
}
"""
with open(os.path.join(dist_dir, "vercel.json"), "w", encoding="utf-8") as f:
    f.write(vercel_config)

# Create zip
if os.path.exists(zip_path):
    os.remove(zip_path)

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, dirs, files in os.walk(dist_dir):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, dist_dir)
            zipf.write(full_path, rel_path)

print("SUCCESS")
print("Deploy dir:", dist_dir)
print("Zip archive:", zip_path, "Size:", os.path.getsize(zip_path), "bytes")
