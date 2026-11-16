<?php
require_once __DIR__ . '/db.php';

[$pdo, $db_type] = get_db_connection();

header('Content-Type: application/json');

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

if ($method === 'POST') {
    // Review action: e.g. validate, false alarm
    $input = json_decode(file_get_contents('php://input'), true);
    $threat_id = $input['threat_id'] ?? null;
    $status = $input['status'] ?? 'VALIDATED';
    $operator = $input['reviewed_by'] ?? 'Duty Operator';

    if ($threat_id) {
        $stmt = $pdo->prepare("UPDATE threats SET status = :status, review_timestamp = :ts, reviewed_by = :op WHERE threat_id = :id");
        $stmt->execute([
            ':status' => $status,
            ':ts' => gmdate('Y-m-d\TH:i:s\Z'),
            ':op' => $operator,
            ':id' => $threat_id
        ]);
        echo json_encode(["status" => "success", "message" => "Threat {$threat_id} updated to {$status}"]);
        exit;
    }
}

// GET all threats
$stmt = $pdo->query("SELECT * FROM threats ORDER BY detected_time DESC");
$threats = $stmt->fetchAll();

echo json_encode($threats);
