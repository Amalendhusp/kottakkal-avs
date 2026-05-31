# Deploy Kottakkal AVS as a PWA on GitHub Pages

## Step 1 — Build the web version (takes 5 seconds)

Open Terminal on your Mac, navigate to the Kottakkal folder, and run:

```bash
cd ~/path/to/Kottakkal        # wherever your Kottakkal folder is
python3 pwa/build_pwa.py
```

This reads the iOS `index.html`, enables the service worker, and writes `pwa/index.html`.

---

## Step 2 — Create a GitHub repository

1. Go to https://github.com/new
2. Repository name: **kottakkal-avs** (or any name you like)
3. Set it to **Public**
4. Click **Create repository**

---

## Step 3 — Push the pwa/ folder as the repo root

In Terminal:

```bash
cd ~/path/to/Kottakkal/pwa

git init
git add .
git commit -m "Initial PWA release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/kottakkal-avs.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

---

## Step 4 — Enable GitHub Pages

1. Go to your repo on GitHub → **Settings** → **Pages**
2. Under *Source*, select **Deploy from a branch**
3. Branch: **main**, Folder: **/ (root)**
4. Click **Save**

GitHub will build and deploy. After ~1 minute your app will be live at:

```
https://YOUR_USERNAME.github.io/kottakkal-avs/
```

---

## Step 5 — Install on your phone as a PWA

**iPhone (Safari):**
1. Open the URL in Safari
2. Tap the Share button (□↑)
3. Tap **Add to Home Screen**
4. Tap **Add** — the app icon appears on your home screen

**Android (Chrome):**
1. Open the URL in Chrome
2. Tap the menu (⋮) → **Add to Home screen**

The app works fully offline after the first visit.

---

## Updating the app

Whenever you update the iOS `index.html`, just re-run the build script and push:

```bash
python3 pwa/build_pwa.py
cd ~/path/to/Kottakkal/pwa
git add index.html
git commit -m "Update to v17"
git push
```

GitHub Pages will auto-deploy within a minute.
