-- AUSS Mission Control Center
-- MySQL Database Schema for XAMPP / MariaDB
-- Database: auss_control

CREATE DATABASE IF NOT EXISTS `auss_control` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `auss_control`;

-- 1. Simulation / Live Playback State
CREATE TABLE IF NOT EXISTS `sim_state` (
    `id` INT PRIMARY KEY,
    `scenario_id` VARCHAR(50),
    `scenario_name` VARCHAR(255),
    `elapsed_s` FLOAT,
    `is_running` INT,
    `sim_speed` FLOAT,
    `last_update_ts` FLOAT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Telemetry Live Snapshot
CREATE TABLE IF NOT EXISTS `telemetry_live` (
    `id` INT PRIMARY KEY,
    `depth_m` FLOAT,
    `speed_mps` FLOAT,
    `heading_deg` FLOAT,
    `pitch_deg` FLOAT,
    `roll_deg` FLOAT,
    `x_m` FLOAT,
    `y_m` FLOAT,
    `uncertainty_m` FLOAT,
    `soc_pct` FLOAT,
    `voltage_v` FLOAT,
    `current_a` FLOAT,
    `power_w` FLOAT,
    `endurance_h` FLOAT,
    `vehicle_mode` VARCHAR(50),
    `failsafe_state` VARCHAR(50),
    `leak_detected` INT,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. AI Threats
CREATE TABLE IF NOT EXISTS `threats` (
    `threat_id` VARCHAR(50) PRIMARY KEY,
    `sensor_type` VARCHAR(50),
    `model_class` VARCHAR(50),
    `confidence` FLOAT,
    `range_m` FLOAT,
    `bearing_deg` FLOAT,
    `bearing_rate_deg_s` FLOAT,
    `range_rate_m_s` FLOAT,
    `cpa_m` FLOAT,
    `tcpa_s` FLOAT,
    `status` VARCHAR(50),
    `detected_time` VARCHAR(50),
    `review_timestamp` VARCHAR(50),
    `reviewed_by` VARCHAR(100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Alerts
CREATE TABLE IF NOT EXISTS `alerts` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `alert_id` VARCHAR(50),
    `severity` VARCHAR(20),
    `message` TEXT,
    `subsystem` VARCHAR(50),
    `timestamp` VARCHAR(50),
    `acknowledged` INT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Default Seed Data
INSERT INTO `sim_state` (`id`, `scenario_id`, `scenario_name`, `elapsed_s`, `is_running`, `sim_speed`, `last_update_ts`) 
VALUES (1, 'AUSS-SIM-001', 'Harbour survey patrol — nominal', 3930.0, 1, 1.0, UNIX_TIMESTAMP())
ON DUPLICATE KEY UPDATE `id`=`id`;

INSERT INTO `telemetry_live` (`id`, `depth_m`, `speed_mps`, `heading_deg`, `pitch_deg`, `roll_deg`, `x_m`, `y_m`, `uncertainty_m`, `soc_pct`, `voltage_v`, `current_a`, `power_w`, `endurance_h`, `vehicle_mode`, `failsafe_state`, `leak_detected`)
VALUES (1, 14.0, 0.71, 3.0, 0.0, 0.0, 542.1, 223.5, 9.4, 77.3, 16.16, 3.92, 63.8, 4.1, 'AUTONOMOUS', 'NOMINAL', 0)
ON DUPLICATE KEY UPDATE `id`=`id`;

INSERT INTO `threats` (`threat_id`, `sensor_type`, `model_class`, `confidence`, `range_m`, `bearing_deg`, `bearing_rate_deg_s`, `range_rate_m_s`, `cpa_m`, `tcpa_s`, `status`, `detected_time`)
VALUES 
('DET-NO-005', 'FLS', 'diver', 0.82, 26.8, -20.2, 0.05, -0.42, 14.2, 38.0, 'UNVALIDATED', 'T+01:06:10'),
('DET-NO-006', 'SSS', 'moored_mine', 0.76, 44.2, 15.0, 0.01, -0.15, 32.0, 85.0, 'UNVALIDATED', 'T+01:09:40')
ON DUPLICATE KEY UPDATE `threat_id`=`threat_id`;

INSERT INTO `alerts` (`alert_id`, `severity`, `message`, `subsystem`, `timestamp`, `acknowledged`)
VALUES ('ALT-001', 'WARNING', 'Contact requires operator review: DET-NO-005', 'Surveillance', 'T+01:06:10', 0)
ON DUPLICATE KEY UPDATE `id`=`id`;
