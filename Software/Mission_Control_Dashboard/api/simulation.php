<?php
require_once __DIR__ . '/db.php';

[$pdo, $db_type] = get_db_connection();

header('Content-Type: application/json');

$input = json_decode(file_get_contents('php://input'), true);
if ($input) {
    $action = $input['action'] ?? null;
    $now = microtime(true);

    if ($action === 'pause') {
        $pdo->prepare("UPDATE sim_state SET is_running = 0, last_update_ts = :ts WHERE id = 1")->execute([':ts' => $now]);
        echo json_encode(["status" => "paused"]);
        exit;
    } else if ($action === 'resume') {
        $pdo->prepare("UPDATE sim_state SET is_running = 1, last_update_ts = :ts WHERE id = 1")->execute([':ts' => $now]);
        echo json_encode(["status" => "resumed"]);
        exit;
    } else if ($action === 'restart') {
        $pdo->prepare("UPDATE sim_state SET elapsed_s = 0.0, is_running = 1, last_update_ts = :ts WHERE id = 1")->execute([':ts' => $now]);
        echo json_encode(["status" => "restarted"]);
        exit;
    } else if ($action === 'set_speed') {
        $speed = (float)($input['speed'] ?? 1.0);
        $pdo->prepare("UPDATE sim_state SET sim_speed = :spd, last_update_ts = :ts WHERE id = 1")->execute([':spd' => $speed, ':ts' => $now]);
        echo json_encode(["status" => "speed_set", "speed" => $speed]);
        exit;
    } else if ($action === 'set_scenario') {
        $scen_id = $input['scenario_id'] ?? 'AUSS-SIM-001';
        $scen_name = $input['scenario_name'] ?? 'Harbour survey patrol — nominal';
        $pdo->prepare("UPDATE sim_state SET scenario_id = :id, scenario_name = :name, elapsed_s = 0.0, is_running = 1, last_update_ts = :ts WHERE id = 1")
            ->execute([':id' => $scen_id, ':name' => $scen_name, ':ts' => $now]);
        echo json_encode(["status" => "scenario_set", "scenario_id" => $scen_id]);
        exit;
    }
}

$sim = $pdo->query("SELECT * FROM sim_state WHERE id = 1")->fetch();
echo json_encode($sim);
