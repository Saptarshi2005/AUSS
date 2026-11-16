<?php
require_once __DIR__ . '/db.php';

[$pdo, $db_type] = get_db_connection();

// Check if Server-Sent Events (SSE) streaming is requested
$is_stream = isset($_GET['stream']) && $_GET['stream'] == '1';

if ($is_stream) {
    header('Content-Type: text/event-stream');
    header('Cache-Control: no-cache');
    header('Connection: keep-alive');
    header('X-Accel-Buffering: no'); // Disable FastCGI buffering in Nginx/Apache

    // Disable output buffering so SSE frames flush immediately
    while (ob_get_level() > 0) {
        ob_end_flush();
    }
    ob_implicit_flush(true);

    $max_iterations = 600; // 10 minutes stream per connection, browser auto-reconnects
    for ($i = 0; $i < $max_iterations; $i++) {
        $telemetry = compute_and_update_telemetry($pdo);
        echo "data: " . json_encode($telemetry) . "\n\n";
        flush();

        if (connection_aborted()) {
            break;
        }
        usleep(1000000); // 1.0 second ticker
    }
    exit;
}

// REST GET / POST
header('Content-Type: application/json');

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'POST') {
    $input = json_decode(file_get_contents('php://input'), true);
    if ($input) {
        // External hardware / test injection
        if (isset($input['navigation']) && isset($input['power'])) {
            $n = $input['navigation'];
            $p = $input['power'];
            $stmt = $pdo->prepare("UPDATE telemetry_live SET 
                depth_m = :depth, speed_mps = :speed, heading_deg = :heading,
                pitch_deg = :pitch, roll_deg = :roll, x_m = :x, y_m = :y,
                uncertainty_m = :uncert, soc_pct = :soc, voltage_v = :v,
                current_a = :a, power_w = :pwr, endurance_h = :endur WHERE id = 1");
            $stmt->execute([
                ':depth' => $n['depth_m'] ?? 14.0,
                ':speed' => $n['speed_mps'] ?? 0.71,
                ':heading' => $n['heading_deg'] ?? 0.0,
                ':pitch' => $n['pitch_deg'] ?? 0.0,
                ':roll' => $n['roll_deg'] ?? 0.0,
                ':x' => $n['x_m'] ?? 0.0,
                ':y' => $n['y_m'] ?? 0.0,
                ':uncert' => $n['uncertainty_1sigma_m'] ?? 2.0,
                ':soc' => $p['battery_soc_pct'] ?? 100.0,
                ':v' => $p['battery_v'] ?? 16.0,
                ':a' => $p['battery_a'] ?? 4.0,
                ':pwr' => $p['power_w'] ?? 60.0,
                ':endur' => $p['est_endurance_h'] ?? 4.0,
            ]);
            echo json_encode(["status" => "updated"]);
            exit;
        }
    }
}

// Normal REST GET
$telemetry = compute_and_update_telemetry($pdo);
echo json_encode($telemetry);

function compute_and_update_telemetry($pdo) {
    $now = microtime(true);

    $sim = $pdo->query("SELECT * FROM sim_state WHERE id = 1")->fetch();
    if (!$sim) {
        return [];
    }

    $elapsed_s = (float)$sim['elapsed_s'];
    $is_running = (int)$sim['is_running'];
    $sim_speed = (float)$sim['sim_speed'];
    $last_update = (float)$sim['last_update_ts'];

    $dt = max(0.0, min(5.0, $now - $last_update)); // Clamp dt between 0 and 5s
    if ($is_running && $dt > 0.05) {
        $elapsed_s += ($dt * $sim_speed);
        $total_duration_s = 6720.0; // 1h 52m
        if ($elapsed_s >= $total_duration_s) {
            $elapsed_s = $total_duration_s;
        }

        // Lawnmower physics
        $leg_period = 380.0;
        $leg = floor($elapsed_s / $leg_period);
        $leg_progress = fmod($elapsed_s, $leg_period) / $leg_period;
        $is_eastbound = ($leg % 2 == 0);

        $x_m = $is_eastbound ? 80.0 + $leg_progress * 500.0 : 580.0 - $leg_progress * 500.0;
        $y_m = 60.0 + ($leg * 45.0) + 10.0 * sin($leg_progress * M_PI);
        $heading_deg = $is_eastbound ? 88.0 + 3.0 * sin($elapsed_s * 0.1) : 268.0 + 3.0 * sin($elapsed_s * 0.1);

        $progress_pct = ($elapsed_s / $total_duration_s) * 100.0;
        $soc_pct = max(15.0, 100.0 - ($progress_pct * 0.39));
        $voltage_v = 12.0 + ($soc_pct / 100.0) * (16.8 - 12.0);
        $power_w = 60.0 + 8.0 * sin($elapsed_s * 0.05);
        $current_a = $power_w / max(1.0, $voltage_v);

        $depth_m = 14.0 + 0.3 * sin($elapsed_s * 0.08);
        $speed_mps = 0.71 + 0.05 * sin($elapsed_s * 0.04);
        $uncertainty_m = 2.0 + 0.0018 * $elapsed_s;
        $endurance_h = max(0.5, (($soc_pct - 20.0) / 100.0 * 504.0) / max(1.0, $power_w));

        // Update database
        $pdo->prepare("UPDATE sim_state SET elapsed_s = :elapsed, last_update_ts = :ts WHERE id = 1")
            ->execute([':elapsed' => $elapsed_s, ':ts' => $now]);

        $pdo->prepare("UPDATE telemetry_live SET 
            depth_m = :depth, speed_mps = :speed, heading_deg = :heading,
            pitch_deg = :pitch, roll_deg = :roll, x_m = :x, y_m = :y,
            uncertainty_m = :uncert, soc_pct = :soc, voltage_v = :v,
            current_a = :a, power_w = :pwr, endurance_h = :endur WHERE id = 1")
            ->execute([
                ':depth' => round($depth_m, 2),
                ':speed' => round($speed_mps, 2),
                ':heading' => round($heading_deg, 1),
                ':pitch' => round(0.3 * sin($elapsed_s * 0.15), 2),
                ':roll' => round(0.4 * cos($elapsed_s * 0.12), 2),
                ':x' => round($x_m, 1),
                ':y' => round($y_m, 1),
                ':uncert' => round($uncertainty_m, 2),
                ':soc' => round($soc_pct, 1),
                ':v' => round($voltage_v, 2),
                ':a' => round($current_a, 2),
                ':pwr' => round($power_w, 1),
                ':endur' => round($endurance_h, 2),
            ]);
    }

    $t = $pdo->query("SELECT * FROM telemetry_live WHERE id = 1")->fetch();

    return [
        "navigation" => [
            "depth_m" => (float)$t['depth_m'],
            "speed_mps" => (float)$t['speed_mps'],
            "heading_deg" => (float)$t['heading_deg'],
            "pitch_deg" => (float)$t['pitch_deg'],
            "roll_deg" => (float)$t['roll_deg'],
            "x_m" => (float)$t['x_m'],
            "y_m" => (float)$t['y_m'],
            "uncertainty_1sigma_m" => (float)$t['uncertainty_m'],
        ],
        "power" => [
            "battery_soc_pct" => (float)$t['soc_pct'],
            "battery_v" => (float)$t['voltage_v'],
            "battery_a" => (float)$t['current_a'],
            "power_w" => (float)$t['power_w'],
            "est_endurance_h" => (float)$t['endurance_h'],
        ],
        "vehicle" => [
            "vehicle_id" => "AUSS-01",
            "mode" => $t['vehicle_mode'],
            "failsafe_state" => $t['failsafe_state'],
            "leak_detected" => (bool)$t['leak_detected'],
        ],
        "playback" => [
            "scenario_id" => $sim['scenario_id'],
            "scenario_name" => $sim['scenario_name'],
            "elapsed_s" => (float)$sim['elapsed_s'],
            "is_running" => (bool)$sim['is_running'],
            "speed" => (float)$sim['sim_speed'],
            "timestamp" => gmdate('Y-m-d\TH:i:s\Z'),
        ]
    ];
}
