#!/usr/bin/env python3
"""
build_pwa.py  —  Convert the iOS WKWebView index.html into a PWA-ready index.html
Run from the Kottakkal/ folder:
    python3 pwa/build_pwa.py
"""
import os, re, shutil

SRC  = os.path.join(os.path.dirname(__file__), '..', 'ios-app', 'KottakkalAVSApp', 'WebApp', 'index.html')
DEST = os.path.join(os.path.dirname(__file__), 'index.html')

print(f"Reading  : {os.path.abspath(SRC)}")
with open(SRC, 'r', encoding='utf-8') as f:
    html = f.read()

# ── 1. Update build comment ──────────────────────────────────────────────────
html = re.sub(r'<!-- build:[\d-]+-v(\d+) -->', lambda m: f'<!-- build:pwa-web-v{m.group(1)} -->', html)

# ── 2. Remove WKWebView no-cache meta tags (not needed for PWA) ─────────────
html = re.sub(r'\s*<meta http-equiv="Cache-Control"[^>]+>\n?', '\n', html)
html = re.sub(r'\s*<meta http-equiv="Pragma"[^>]+>\n?', '\n', html)
html = re.sub(r'\s*<meta http-equiv="Expires"[^>]+>\n?', '\n', html)

# ── 3. Add apple-touch-icon link in <head> ───────────────────────────────────
if 'apple-touch-icon' not in html:
    html = html.replace(
        '<link rel="icon" href="./icons/app-icon.svg" type="image/svg+xml">',
        '<link rel="icon" href="./icons/app-icon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="./icons/apple-touch-icon.png">'
    )

# ── 4. Make manifest link active (remove the comment if present) ─────────────
html = html.replace(
    '<!-- manifest not used inside WKWebView native context -->',
    ''
)
# Ensure manifest link is present and uncommented
if '<link rel="manifest"' not in html:
    html = html.replace(
        '<link rel="apple-touch-icon"',
        '<link rel="manifest" href="./manifest.webmanifest">\n<link rel="apple-touch-icon"'
    )

# ── 5. Enable service worker registration ────────────────────────────────────
SW_COMMENT = '// Service worker disabled: file:// protocol is not supported in WKWebView.'
SW_CODE = """\
// Register service worker for PWA offline support
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function() {
    navigator.serviceWorker.register('./sw.js').then(function(reg) {
      console.log('SW registered:', reg.scope);
    }).catch(function(err) {
      console.log('SW registration failed:', err);
    });
  });
}"""

if SW_COMMENT in html:
    # Replace the disabled comment (and the next line) with the registration code
    html = re.sub(
        r'// Service worker disabled:.*?\n// All caching.*?\n',
        SW_CODE + '\n',
        html,
        count=1,
        flags=re.DOTALL
    )
elif 'serviceWorker' not in html:
    # Just append before closing </script>
    html = html.replace('</script>\n</body>', SW_CODE + '\n</script>\n</body>', 1)

# ── 6. Write output ──────────────────────────────────────────────────────────
with open(DEST, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Written  : {os.path.abspath(DEST)}")
print(f"Size     : {os.path.getsize(DEST):,} bytes")
print()
print("✅  PWA build complete!")
print("   Your pwa/ folder is ready to push to GitHub Pages.")
