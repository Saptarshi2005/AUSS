<?php
// AUSS Mission Control Center - Database Layer (MySQL / SQLite with Auto-Failover)
// Designed for seamless execution in XAMPP, LAMP, or standalone PHP environments.

header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type, Authorization, X-Requested-With');

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'OPTIONS') {
    http_response_code(200);
    exit;
}

function get_db_connection() {
    static $pdo = null;
    static $db_type = 'none';

    if ($pdo !== null) {
        return [$pdo, $db_type];
    }

    $mysql_host = getenv('MYSQL_HOST') ?: '127.0.0.1';
    $mysql_port = getenv('MYSQL_PORT') ?: '3306';
    $mysql_user = getenv('MYSQL_USER') ?: 'root';
    $mysql_pass = getenv('MYSQL_PASS') !== false ? getenv('MYSQL_PASS') : '';
    $mysql_db   = getenv('MYSQL_DATABASE') ?: 'auss_control';

    // Try MySQL first (Standard XAMPP stack)
    try {
        $root_dsn = "mysql:host={$mysql_host};port={$mysql_port};charset=utf8mb4";
        $tmp_pdo = new PDO($root_dsn, $mysql_user, $mysql_pass, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_TIMEOUT => 2,
        ]);
        $tmp_pdo->exec("CREATE DATABASE IF NOT EXISTS `{$mysql_db}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci");
        
        $dsn = "mysql:host={$mysql_host};port={$mysql_port};dbname={$mysql_db};charset=utf8mb4";
        $pdo = new PDO($dsn, $mysql_user, $mysql_pass, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $db_type = 'mysql';
        init_schema($pdo, 'mysql');
        return [$pdo, $db_type];
    } catch (Exception $e) {
        // MySQL not running or credentials invalid - fallback to SQLite
    }

    // SQLite Fallback (Zero configuration required)
    $sqlite_path = __DIR__ . '/auss_control.sqlite';
    try {
        $pdo = new PDO("sqlite:" . $sqlite_path, null, null, [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $db_type = 'sqlite';
        init_schema($pdo, 'sqlite');
        return [$pdo, $db_type];
    } catch (Exception $e) {
        http_response_code(500);
        echo json_encode(["status" => "error", "message" => "Database initialization failed: " . $e->getMessage()]);
        exit;
    }
}

function init_schema($pdo, $type) {
    $auto_inc = ($type === 'mysql') ? "INT AUTO_INCREMENT PRIMARY KEY" : "INTEGER PRIMARY KEY AUTOINCREMENT";
    $text_type = ($type === 'mysql') ? "TEXT" : "TEXT";

    // 1. Simulation / Live State Table
    $pdo->exec("CREATE TABLE IF NOT EXISTS sim_state (
        id INT PRIMARY KEY,
        scenario_id VARCHAR(50),
        scenario_name VARCHAR(255),
        elapsed_s FLOAT,
        is_running INT,
        sim_speed FLOAT,
        last_update_ts FLOAT
    )");

    // 2. Telemetry Live Snapshot Table
    $pdo->exec("CREATE TABLE IF NOT EXISTS telemetry_live (
        id INT PRIMARY KEY,
        depth_m FLOAT,
        speed_mps FLOAT,
        heading_deg FLOAT,
        pitch_deg FLOAT,
        roll_deg FLOAT,
        x_m FLOAT,
        y_m FLOAT,
        uncertainty_m FLOAT,
        soc_pct FLOAT,
        voltage_v FLOAT,
        current_a FLOAT,
        power_w FLOAT,
        endurance_h FLOAT,
        vehicle_mode VARCHAR(50),
        failsafe_state VARCHAR(50),
        leak_detected INT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )");

    // 3. Threats Table
    $pdo->exec("CREATE TABLE IF NOT EXISTS threats (
        threat_id VARCHAR(50) PRIMARY KEY,
        sensor_type VARCHAR(50),
        model_class VARCHAR(50),
        confidence FLOAT,
        range_m FLOAT,
        bearing_deg FLOAT,
        bearing_rate_deg_s FLOAT,
        range_rate_m_s FLOAT,
        cpa_m FLOAT,
        tcpa_s FLOAT,
        status VARCHAR(50),
        detected_time VARCHAR(50),
        review_timestamp VARCHAR(50),
        reviewed_by VARCHAR(100)
    )");

    // 4. Alerts Table
    $pdo->exec("CREATE TABLE IF NOT EXISTS alerts (
        id {$auto_inc},
        alert_id VARCHAR(50),
        severity VARCHAR(20),
        message TEXT,
        subsystem VARCHAR(50),
        timestamp VARCHAR(50),
        acknowledged INT DEFAULT 0
    )");

    // Seed initial row if empty
    $stmt = $pdo->query("SELECT COUNT(*) as cnt FROM sim_state");
    $row = $stmt->fetch();
    if ($row['cnt'] == 0) {
        $now = microtime(true);
        $pdo->exec("INSERT INTO sim_state (id, scenario_id, scenario_name, elapsed_s, is_running, sim_speed, last_update_ts) 
                    VALUES (1, 'AUSS-SIM-001', 'Harbour survey patrol — nominal', 3930.0, 1, 1.0, {$now})");

        $pdo->exec("INSERT INTO telemetry_live (id, depth_m, speed_mps, heading_deg, pitch_deg, roll_deg, x_m, y_m, uncertainty_m, soc_pct, voltage_v, current_a, power_w, endurance_h, vehicle_mode, failsafe_state, leak_detected)
                    VALUES (1, 14.0, 0.71, 3.0, 0.0, 0.0, 542.1, 223.5, 9.4, 77.3, 16.16, 3.92, 63.8, 4.1, 'AUTONOMOUS', 'NOMINAL', 0)");

        $pdo->exec("INSERT INTO threats (threat_id, sensor_type, model_class, confidence, range_m, bearing_deg, bearing_rate_deg_s, range_rate_m_s, cpa_m, tcpa_s, status, detected_time)
                    VALUES ('DET-NO-005', 'FLS', 'diver', 0.82, 26.8, -20.2, 0.05, -0.42, 14.2, 38.0, 'UNVALIDATED', 'T+01:06:10')");
        
        $pdo->exec("INSERT INTO threats (threat_id, sensor_type, model_class, confidence, range_m, bearing_deg, bearing_rate_deg_s, range_rate_m_s, cpa_m, tcpa_s, status, detected_time)
                    VALUES ('DET-NO-006', 'SSS', 'moored_mine', 0.76, 44.2, 15.0, 0.01, -0.15, 32.0, 85.0, 'UNVALIDATED', 'T+01:09:40')");

        $pdo->exec("INSERT INTO alerts (alert_id, severity, message, subsystem, timestamp, acknowledged)
                    VALUES ('ALT-001', 'WARNING', 'Contact requires operator review: DET-NO-005', 'Surveillance', 'T+01:06:10', 0)");
    }
}
