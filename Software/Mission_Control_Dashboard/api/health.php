<?php
require_once __DIR__ . '/db.php';

[$pdo, $db_type] = get_db_connection();

header('Content-Type: application/json');

echo json_encode([
    'status' => 'healthy',
    'backend' => 'xampp_php',
    'database' => $db_type,
    'server_time' => gmdate('Y-m-d\TH:i:s\Z'),
    'vehicle_id' => 'AUSS-01',
    'system' => 'Autonomous Underwater Surveillance Submarine',
    'architecture' => 'ROS 2 Humble / Teensy 4.1 / Jetson Orin Nano / XAMPP Apache PHP'
]);
