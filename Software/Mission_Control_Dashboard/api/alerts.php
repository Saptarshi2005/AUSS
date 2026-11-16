<?php
require_once __DIR__ . '/db.php';

[$pdo, $db_type] = get_db_connection();

header('Content-Type: application/json');

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

if ($method === 'POST') {
    $input = json_decode(file_get_contents('php://input'), true);
    $alert_id = $input['alert_id'] ?? null;
    if ($alert_id) {
        $stmt = $pdo->prepare("UPDATE alerts SET acknowledged = 1 WHERE alert_id = :id");
        $stmt->execute([':id' => $alert_id]);
        echo json_encode(["status" => "success", "message" => "Alert {$alert_id} acknowledged"]);
        exit;
    }
}

// GET alerts
$stmt = $pdo->query("SELECT * FROM alerts ORDER BY id DESC");
$alerts = $stmt->fetchAll();

echo json_encode($alerts);
