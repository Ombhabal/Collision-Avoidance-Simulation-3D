#!/usr/bin/env python3
"""Embed three.js r128 into index.html so the simulator runs completely offline.

Usage:  python embed_three.py three.min.js index.html

Get three.min.js once (with internet) from
  https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js
and save it next to this script (open the link, then Ctrl+S).
"""

import re, sys

if len(sys.argv) < 2:
    sys.exit("Usage: python embed_three.py three.min.js index.html")
lib_path = sys.argv[1]
path = sys.argv[2] if len(sys.argv) > 2 else "index.html"

lib = open(lib_path, encoding="utf-8", errors="replace").read()
head = lib.lstrip()[:120].replace("\n", " ")
print("file:", lib_path, "-", round(len(lib) / 1024), "KB; starts with:", head)

if lib.lstrip().startswith("<"):
    sys.exit(
        "This is a web page (HTML), not the JavaScript file. Open the link in a browser and save the page with Ctrl+S "
        "as 'three.min.js' (or use right-click > Save link as). Nothing changed."
    )
if "WebGLRenderer" not in lib or len(lib) < 400_000:
    sys.exit(
        "This does not look like the full three.min.js (it should be about 600 KB and contain WebGLRenderer). Nothing changed."
    )
m = re.search(r"three\.js r(\d+)", lib) or re.search(
    r"""REVISION\s*=\s*["'](\d+)["']""", lib
)
rev = m.group(1) if m else None
if rev and rev != "128":
    sys.exit(
        "This is three.js r%s, but the simulator needs r128. Nothing changed." % rev
    )
if not rev and not re.search(r"""["']128["']""", lib):
    sys.exit("Could not find the version number 128 in this file. Nothing changed.")

html = open(path, encoding="utf-8").read()
pat = re.compile(
    r'<script\s+src="https://cdnjs\.cloudflare\.com/ajax/libs/three\.js/r128/three\.min\.js"[^>]*>\s*</script>',
    re.S,
)
if not pat.search(html):
    sys.exit(
        "The CDN <script> tag for three.js was not found in %s (already embedded?). Nothing changed."
        % path
    )
html = pat.sub(
    lambda m_: "<script>\n" + lib.replace("</script>", "<\\/script>") + "\n</script>",
    html,
    count=1,
)
open(path, "w", encoding="utf-8").write(html)
print("three.js r128 embedded in", path, "-", round(len(html) / 1e6, 2), "MB")
