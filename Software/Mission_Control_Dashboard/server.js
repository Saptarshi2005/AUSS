/**
 * AUSS Naval Mission Control Center - Standalone Production HTTP Server
 * Zero external dependencies: Uses native Node.js http, fs, and path modules.
 */

import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || '0.0.0.0';
const DIST_DIR = path.join(__dirname, 'dist');

const MIME_TYPES = {
  '.html': 'text/html; charset=UTF-8',
  '.js': 'application/javascript; charset=UTF-8',
  '.css': 'text/css; charset=UTF-8',
  '.json': 'application/json; charset=UTF-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
  '.webp': 'image/webp',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf',
};

const server = http.createServer((req, res) => {
  // Normalize URL and remove query strings
  const parsedUrl = new URL(req.url, `http://${req.headers.host}`);
  let pathname = parsedUrl.pathname;

  // Sanitize path to prevent directory traversal
  let safePath = path.normalize(pathname).replace(/^(\.\.[\/\\])+/, '');
  let filePath = path.join(DIST_DIR, safePath);

  // Check if target is a file or directory
  fs.stat(filePath, (err, stats) => {
    if (!err && stats.isDirectory()) {
      filePath = path.join(filePath, 'index.html');
    }

    // Attempt to read the requested file
    fs.readFile(filePath, (readErr, content) => {
      if (readErr) {
        // SPA Fallback: Serve index.html for unknown client-side routes
        const fallbackPath = path.join(DIST_DIR, 'index.html');
        fs.readFile(fallbackPath, (fallbackErr, fallbackContent) => {
          if (fallbackErr) {
            res.writeHead(500, { 'Content-Type': 'text/plain' });
            res.end('500 Internal Server Error: dist/index.html not found. Run npm run build first.');
            return;
          }
          res.writeHead(200, {
            'Content-Type': 'text/html; charset=UTF-8',
            'Cache-Control': 'no-cache, no-store, must-revalidate',
          });
          res.end(fallbackContent);
        });
        return;
      }

      // Successful file read
      const ext = path.extname(filePath).toLowerCase();
      const contentType = MIME_TYPES[ext] || 'application/octet-stream';
      
      // Aggressive caching for hashed assets, no-cache for index.html
      const cacheControl = ext === '.html'
        ? 'no-cache, no-store, must-revalidate'
        : 'public, max-age=31536000, immutable';

      res.writeHead(200, {
        'Content-Type': contentType,
        'Cache-Control': cacheControl,
      });
      res.end(content);
    });
  });
});

server.listen(PORT, HOST, () => {
  console.log(`\n=============================================================`);
  console.log(`  AUSS | NAVAL MISSION CONTROL CENTER (PRODUCTION SERVER)`);
  console.log(`  Autonomous Underwater Surveillance Submarine Prototype`);
  console.log(`=============================================================`);
  console.log(`  Local:            http://localhost:${PORT}`);
  console.log(`  Network (LAN):    http://${HOST === '0.0.0.0' ? '127.0.0.1' : HOST}:${PORT}`);
  console.log(`  Serving Folder:   ${DIST_DIR}`);
  console.log(`  Press Ctrl+C to terminate the server.\n`);
});
