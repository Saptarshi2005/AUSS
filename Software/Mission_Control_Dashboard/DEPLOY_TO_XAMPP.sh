#!/usr/bin/env bash
# AUSS Mission Control Center - Deploy to XAMPP Script (macOS / Linux)
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================================"
echo "AUSS MISSION CONTROL CENTER — DEPLOYING TO XAMPP LOCALHOST"
echo "================================================================================"

# Find XAMPP htdocs directory
HTDOCS=""
if [ -d "/Applications/XAMPP/xamppfiles/htdocs" ]; then
    HTDOCS="/Applications/XAMPP/xamppfiles/htdocs"
elif [ -d "/opt/lampp/htdocs" ]; then
    HTDOCS="/opt/lampp/htdocs"
elif [ -n "$1" ] && [ -d "$1" ]; then
    HTDOCS="$1"
fi

if [ -z "$HTDOCS" ]; then
    echo "❌ Error: XAMPP htdocs directory not found automatically."
    echo "Usage: ./DEPLOY_TO_XAMPP.sh /path/to/xampp/htdocs"
    exit 1
fi

DEST="$HTDOCS/auss"
echo "Target Deployment Directory: $DEST"
mkdir -p "$DEST"

echo "Syncing production frontend and PHP backend..."
cp -r index.html AUSS_Mission_Control_Center.html api storage .htaccess "$DEST/"

echo ""
echo "================================================================================"
echo "✅ DEPLOYMENT SUCCESSFUL!"
echo "================================================================================"
echo "Open the following URL in your web browser:"
echo "👉 http://localhost/auss/"
echo "   or: http://localhost/auss/index.html"
echo ""
echo "API Endpoints active on XAMPP:"
echo "• Health check:  http://localhost/auss/api/health.php"
echo "• Live Telemetry: http://localhost/auss/api/telemetry.php"
echo "• Live SSE Stream: http://localhost/auss/api/telemetry.php?stream=1"
echo "• MySQL Schema:   http://localhost/auss/storage/auss_mysql_schema.sql"
echo "================================================================================"
