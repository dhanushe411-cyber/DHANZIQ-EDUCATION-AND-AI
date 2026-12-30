"""Builds a clean Cloudflare static asset folder (dist-cf/) excluding >25 MiB PDFs and local backend files."""
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist-cf")

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)

# Copy root HTML files
for name in os.listdir(ROOT):
    if name.endswith(".html"):
        shutil.copy2(os.path.join(ROOT, name), os.path.join(OUT, name))

# Copy web folders
for folder in ("css", "js", "images", "subjects", "upsc", "program"):
    src = os.path.join(ROOT, folder)
    if os.path.isdir(src):
        shutil.copytree(src, os.path.join(OUT, folder))

# Copy PDFs strictly under Cloudflare's 25 MiB static asset limit
os.makedirs(os.path.join(OUT, "pdfs"), exist_ok=True)
skipped = []
copied_pdfs = []
for name in sorted(os.listdir(os.path.join(ROOT, "pdfs"))):
    src = os.path.join(ROOT, "pdfs", name)
    if not os.path.isfile(src):
        continue
    size_mb = os.path.getsize(src) / (1024 * 1024)
    if size_mb <= 24.5:
        shutil.copy2(src, os.path.join(OUT, "pdfs", name))
        copied_pdfs.append(f"{name} ({size_mb:.1f} MB)")
    else:
        skipped.append(f"{name} ({size_mb:.1f} MB - exceeds 25 MiB static limit)")

# Write small helpful _headers for PDFs & security
with open(os.path.join(OUT, "_headers"), "w", encoding="utf-8") as f:
    f.write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")

# Write netlify.toml for direct static publish (no build command needed)
with open(os.path.join(OUT, "netlify.toml"), "w", encoding="utf-8") as f:
    f.write('[build]\n  publish = "."\n')

# Copy _redirects and robots.txt if present
for extra in ("_redirects", "robots.txt"):
    ep = os.path.join(ROOT, extra)
    if os.path.isfile(ep):
        shutil.copy2(ep, os.path.join(OUT, extra))

print("Built dist-cf/ successfully!")
print("Copied PDFs:", ", ".join(copied_pdfs))
if skipped:
    print("Skipped PDFs:", ", ".join(skipped))
