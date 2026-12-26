# IRON LOG — private workout tracker

A small, installable, offline-first workout website/PWA. It uses no backend, login, paid service, analytics or third-party image host. All workout data is stored in the browser's local storage on the device and browser origin where you use it.

## Included

- Your current 3-day split: Upper body, Lower body and Full body (18 exercises total).
- A separate, locally stored SVG exercise illustration for every exercise.
- Log weight, reps and optional notes for each set.
- Previous performance displayed on the exercise screen.
- Rest timer with 60 / 90 / 120 / 180 second presets.
- Session history and a per-exercise strength chart.
- Local JSON export and restore.
- PWA manifest and service worker; core app and all 18 exercise illustrations are cached for offline use after first successful load.
- Dark design, responsive on iPhone and desktop.

## Run locally

The service worker and install prompt require a secure context (HTTPS or localhost). From this folder run:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000` in a browser. For iPhone testing, deploy to HTTPS as described below; `localhost` on your computer is not the same as your iPhone.

## Deploy free with GitHub Pages

1. Create a GitHub account if you do not already have one.
2. Create a new repository, for example `iron-log`.
3. Upload the **contents** of this folder to the repository root (`index.html`, `app.js`, `styles.css`, `manifest.webmanifest`, `sw.js`, `assets/`, and this README).
4. In the repository, open **Settings → Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then save.
6. Wait for GitHub Pages to publish. The site URL will look like `https://YOUR-USERNAME.github.io/iron-log/`.
7. Open that URL in Safari on your iPhone. Tap **Share → Add to Home Screen → Add**. Launch IRON LOG from the new home-screen icon.

GitHub Pages is static hosting; it does not receive your workout data. The data remains in the browser on your device.

## Alternative: Netlify Drop

1. Open Netlify Drop: https://app.netlify.com/drop
2. Drag the complete `iron-log` folder onto the page (or a ZIP containing its contents).
3. Netlify will publish a temporary site and provide an HTTPS URL. You can rename the site in Netlify's site settings.
4. Open the HTTPS URL in iPhone Safari and choose **Share → Add to Home Screen**.

## Important data and privacy notes

- Local-only means there is **no cloud sync**. A workout entered on your iPhone will not automatically appear on your laptop or a replacement phone.
- Browser storage is tied to the website's origin. If you change hosting provider or domain, the new site starts with a separate empty store. Export a backup before moving domains or browsers.
- Export a backup regularly from **Settings (gear) → Download backup**. Store the JSON file somewhere safe. Use **Restore a backup** to import it later; importing replaces the current local data.
- Clearing Safari website data, using private browsing, or losing the device can remove local data. iOS may manage website storage; backups are strongly recommended.
- This project has no account system or server-side copy. Anyone with access to your unlocked device/browser profile may be able to view its local workout data.

## Customisation

Edit the `PROGRAM` array near the top of `app.js` to change exercise names, sets or rep ranges. Each exercise's fourth field is the matching SVG filename in `assets/exercises/`. Keep filenames aligned when changing exercises.
