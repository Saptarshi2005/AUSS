<?php
// AUSS API Router for XAMPP / Apache
$uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

if (strpos($uri, 'health') !== false) {
    require __DIR__ . '/health.php';
} else if (strpos($uri, 'telemetry') !== false) {
    require __DIR__ . '/telemetry.php';
} else if (strpos($uri, 'threats') !== false) {
    require __DIR__ . '/threats.php';
} else if (strpos($uri, 'alerts') !== false) {
    require __DIR__ . '/alerts.php';
} else if (strpos($uri, 'simulation') !== false) {
    require __DIR__ . '/simulation.php';
} else if (strpos($uri, 'documents') !== false) {
    require __DIR__ . '/documents.php';
} else {
    require __DIR__ . '/health.php';
}
