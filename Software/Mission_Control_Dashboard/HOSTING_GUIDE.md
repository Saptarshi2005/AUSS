# AUSS | NAVAL MISSION CONTROL CENTER — HOSTING & DEPLOYMENT GUIDE

This guide provides step-by-step instructions for hosting and opening the **AUSS Mission Control Center Dashboard**:

1. **Zero-Setup Local Execution (Just Double-Click `index.html`)** — No servers, no node, no commands needed.
2. **Local & Lab Network Hosting** (Instant access across your local network)
3. **Free Cloud Hosting (Vercel, Netlify, GitHub Pages)** (Publicly accessible URL for demonstrations)
4. **Docker Container Hosting** (Production containerization with Nginx)
5. **Standard Web Server Hosting (Nginx / Apache)** (On Linux servers or Raspberry Pi / Jetson)

---

## 0. Option 0: Zero-Setup Local Execution (Double-Click in Browser)

The dashboard is bundled into a **100% self-contained single HTML file** (`index.html`, `dist/index.html`, and `AUSS_Mission_Control_Center.html`).
All React components, JavaScript logic, Tailwind CSS styles, Leaflet mapping tools, audio synthesizers, and reference schematics are base64-inlined directly into this file.

### How to Open Locally:
1. Double-click **`index.html`** (or **`AUSS_Mission_Control_Center.html`**) directly in your project folder.
2. It immediately opens in your default web browser (Safari, Chrome, Brave, Edge, Firefox) using the `file://` protocol.
3. **No node, no npm, no python backend, and no network connection required!**
4. All 36 operational modules, radar canvas, polar sonar, and client-side SITL simulation physics work completely offline out of the box.
5. You can copy this single `index.html` file onto a USB flash drive or email it to project reviewers.

### How to Use the Same File for Hosting:
* **The file named `index.html` IS the exact file you upload to host your website.**
* All web servers and static hosts (Netlify, GitHub Pages, Vercel, AWS S3, Apache, Nginx, cPanel) look for `index.html` as the root entry point.
* Simply drag and drop `index.html` (or the `dist/` directory) onto Netlify Drop or your host's web root, and your site is instantly live!

---

## 0.1 Full-Stack One-Click Launchers (Backend + Live WebSocket Streaming)

If you want the complete naval mission control center with persistent SQLite database (`storage/auss_control.db`), real-time WebSocket telemetry, and REST endpoints:

* **macOS**: Double-click **`START_AUSS.command`** in Finder (or run `./START_AUSS.command`).
* **Linux**: Run **`./START_AUSS.sh`** in terminal.
* **Windows**: Double-click **`START_AUSS.bat`**.

To cleanly stop all background processes:
* **macOS / Linux**: Run **`./STOP_AUSS.sh`**.
* **Windows**: Double-click **`STOP_AUSS.bat`**.

---

## 0.2 Running on XAMPP Server (Apache + PHP + MySQL) on Localhost

The AUSS Mission Control Center includes a native **PHP & MySQL REST backend** (`api/`) with **Server-Sent Events (SSE) real-time streaming** designed specifically for XAMPP!

### How to Run in XAMPP:
1. Start **Apache** and **MySQL** in your XAMPP Control Panel.
2. Deploy to your XAMPP `htdocs` directory:
   * **macOS / Linux**: Run `./DEPLOY_TO_XAMPP.sh` (or copy this folder to `/Applications/XAMPP/xamppfiles/htdocs/auss/`).
   * **Windows**: Double-click `DEPLOY_TO_XAMPP.bat` (or copy this folder to `C:\xampp\htdocs\auss\`).
3. Open in your web browser:
   * **👉 `http://localhost/auss/`** (or `http://localhost/auss/index.html`)

### What Happens Automatically:
* **Real-time Live Telemetry**: The dashboard establishes an SSE live connection to `http://localhost/auss/api/telemetry.php?stream=1`, streaming live updates (depth, speed, heading, battery discharge, coordinates) at 1 Hz directly from Apache!
* **Database Connection**: The PHP backend connects automatically to MySQL (`localhost:3306`, user `root`, no password, database `auss_control`). If MySQL is not running, it gracefully falls back to SQLite.
* **Header Status**: The command header will display `XAMPP PHP` in vibrant green (`ONLINE`).
* **Database Schema**: To view or import the MySQL schema via phpMyAdmin, open `http://localhost/phpmyadmin` and import `storage/auss_mysql_schema.sql`.

---

## 1. Option A: Local & Lab Network Hosting (Easiest & Fastest)

Use this method to demonstrate the dashboard in your lab, classroom, or presentation room. Anyone connected to the same Wi-Fi network can view the dashboard on their phone, tablet, or laptop.

### Method 1: Using the Standalone Node.js Server (Recommended)
The project includes a production HTTP server with zero external dependencies (`server.js`).
```bash
# 1. Compile the latest production assets (if not already built)
npm run build

# 2. Start the production server
npm run serve
# (or: node server.js)
```

**Access URLs**:
* **On your machine**: `http://localhost:3000`
* **On other devices on the same Wi-Fi**: `http://<YOUR_LOCAL_IP>:3000` (e.g. `http://192.168.1.50:3000`)
*(Find your IP on Mac with `ipconfig getifaddr en0` or on Windows with `ipconfig`)*.

---

## 2. Option B: Free Cloud Hosting (Public URL for Reviews & Project Submission)

### Option B1: Deploy to Vercel (1-Click / CLI)
The project includes a ready-to-use `vercel.json`.

**Via Vercel Web Dashboard**:
1. Push this folder to a GitHub repository (e.g. `github.com/your-username/auss-dashboard`).
2. Go to [vercel.com](https://vercel.com) and click **"Add New Project"**.
3. Import your GitHub repository.
4. Framework Preset will auto-detect **Vite**. Click **"Deploy"**.
5. Your dashboard will be live on a free secure domain (e.g. `https://auss-dashboard.vercel.app`).

**Via Vercel CLI**:
```bash
npm i -g vercel
vercel
```

---

### Option B2: Deploy to Netlify
The project includes a ready-to-use `netlify.toml`.

**Via Netlify Drag & Drop**:
1. Run `npm run build` to generate the `dist/` directory.
2. Go to [app.netlify.com/drop](https://app.netlify.com/drop).
3. Drag and drop the `dist` folder directly onto the page!
4. Netlify will immediately publish your live site with an instant HTTPS URL.

**Via Netlify CLI**:
```bash
npm i -g netlify-cli
netlify deploy --prod --dir=dist
```

---

### Option B3: Deploy to GitHub Pages (Automated CI/CD)
The project includes `.github/workflows/deploy.yml`.

1. Push this project to a GitHub repository.
2. Go to your repository **Settings** $\rightarrow$ **Pages**.
3. Under **Build and deployment** $\rightarrow$ **Source**, select **"GitHub Actions"**.
4. Push to `main` branch: GitHub Actions will automatically compile and publish the site to:
   `https://<your-username>.github.io/<repo-name>/`
*(Because we configured relative paths `base: './'` in `vite.config.ts`, all subpaths work seamlessly!)*

---

## 3. Option C: Docker Container Hosting

The project includes a multi-stage `Dockerfile`, `nginx.conf`, and `docker-compose.yml`.

```bash
# Build and run the production container in the background:
docker compose up -d --build

# View container status:
docker compose ps

# Access the dashboard:
# http://localhost:3000

# Stop container:
docker compose down
```

---

## 4. Option D: Traditional Nginx on Linux / Ubuntu / Jetson

If you are hosting on an onboard NVIDIA Jetson or dedicated Linux server:

1. Install Nginx:
   ```bash
   sudo apt update && sudo apt install -y nginx
   ```
2. Build the production files:
   ```bash
   npm run build
   ```
3. Copy the `dist` folder to the web root:
   ```bash
   sudo rm -rf /var/www/html/*
   sudo cp -r dist/* /var/www/html/
   ```
4. Copy `nginx.conf`:
   ```bash
   sudo cp nginx.conf /etc/nginx/sites-available/default
   sudo systemctl restart nginx
   ```

---

## 5. Live Vehicle Telemetry Integration in Production

To connect the hosted dashboard to live submarine hardware:
1. Open the dashboard in your browser.
2. Click the **OPERATING MODE** toggle in the top navigation bar to switch from `SIMULATION` to `LIVE HARDWARE`.
3. Open **Page 14 (System Configuration)** $\rightarrow$ **API & Connection**.
4. Set the **ROS 2 WebSocket / REST Endpoint** (defaults to `http://localhost:8000/api/v1/telemetry` or your vehicle's static IP `http://192.168.2.2:8000/api/v1/telemetry`).
5. Click **"Save Settings"**. The dashboard will poll or subscribe to real vehicle odometry, Keller 7LD depth, DVL velocity vectors, and battery BMS state.
