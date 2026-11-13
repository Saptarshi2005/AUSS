import math
import asyncio
import datetime
from typing import Dict, Any, List, Optional

class SimulationEngine:
    def __init__(self):
        self.is_running = True
        self.simulation_speed = 10 # Default matching screenshot (10x)
        self.current_time_s = 4020 # T+01:07:00 (4020 seconds) from screenshot
        self.active_scenario_id = "AUSS-SIM-001"
        self.failsafe_state = "NOMINAL"
        self.active_waypoint_index = 11 # WP12 (0-indexed 11) from screenshot
        self.total_waypoints = 16
        
        # Scenarios metadata
        self.scenarios = {
            "AUSS-SIM-001": {
                "name": "Harbour survey patrol — nominal",
                "description": "Lawnmower FLS survey of the simulated basin at 12–14 m, return to recovery point, surface GNSS fix and drift discharge (§5.3).",
                "duration_s": 6720,
                "target_depth_m": 14.0,
                "waypoints": 16
            },
            "AUSS-SIM-002": {
                "name": "Deep Trench Bathymetry & DVL Bottom Lock",
                "description": "Cross-section seabed mapping down to 42m with active DVL-A50 acoustic lock and EKF dead-reckoning uncertainty modeling.",
                "duration_s": 5400,
                "target_depth_m": 42.0,
                "waypoints": 12
            },
            "AUSS-SIM-003": {
                "name": "Low-Battery Ascent & Satellite Mast Alert",
                "description": "Failsafe state-machine verification (§4.7): NOMINAL -> LOW_BATT_ASCENT -> SATCOM_TX -> AWAIT_ACK -> DOCK_TRANSIT -> CHARGING.",
                "duration_s": 3600,
                "target_depth_m": 18.0,
                "waypoints": 8
            },
            "AUSS-SIM-004": {
                "name": "Perimeter Threat & Diver Contact Detection",
                "description": "Forward-looking sonar surveillance with YOLOv8 TensorRT object classification (swimmer, naval mine, debris) and analyst review.",
                "duration_s": 4800,
                "target_depth_m": 12.0,
                "waypoints": 10
            },
            "AUSS-SIM-005": {
                "name": "Acoustic Silence & Autonomous Recovery",
                "description": "Loss of acoustic telemetry uplink simulation triggering lost-comms timer and surface loiter transition.",
                "duration_s": 3600,
                "target_depth_m": 15.0,
                "waypoints": 6
            }
        }

    def set_scenario(self, scenario_id: str):
        if scenario_id in self.scenarios:
            self.active_scenario_id = scenario_id
            self.current_time_s = 0
            self.active_waypoint_index = 0
            self.failsafe_state = "NOMINAL"

    def pause(self):
        self.is_running = False

    def resume(self):
        self.is_running = True

    def restart(self):
        self.current_time_s = 0
        self.active_waypoint_index = 0
        self.failsafe_state = "NOMINAL"
        self.is_running = True

    def set_speed(self, speed: int):
        self.simulation_speed = max(1, min(60, speed))

    def set_time(self, time_s: int):
        scenario = self.scenarios[self.active_scenario_id]
        self.current_time_s = max(0, min(scenario["duration_s"], time_s))

    def step(self, delta_t_wall_s: float = 1.0):
        if not self.is_running:
            return
        
        scenario = self.scenarios[self.active_scenario_id]
        self.current_time_s += int(delta_t_wall_s * self.simulation_speed)
        if self.current_time_s >= scenario["duration_s"]:
            self.current_time_s = scenario["duration_s"]

        # Calculate waypoint progression
        progress_ratio = self.current_time_s / scenario["duration_s"]
        total_wps = scenario["waypoints"]
        self.active_waypoint_index = min(total_wps - 1, int(progress_ratio * total_wps))

    def get_current_state(self) -> Dict[str, Any]:
        scenario = self.scenarios[self.active_scenario_id]
        t = self.current_time_s
        total_t = scenario["duration_s"]
        progress_pct = round((t / total_t) * 100, 1)

        # 4S10P Li-ion Battery Model: 14.4V nom, 16.8V max, 12.0V min, 504 Wh capacity
        # Discharge from 100% at t=0 down to ~62% at total_t
        soc = max(15.0, 100.0 - (progress_pct * 0.39)) # ~77.3% at T+01:07:00
        voltage = 12.0 + (soc / 100.0) * (16.8 - 12.0)
        # Thrusters draw variable power based on speed and dynamic maneuvers
        power_w = 60.0 + 8.0 * math.sin(t * 0.05) + 3.0 * math.cos(t * 0.12)
        current_a = power_w / max(10.0, voltage)
        remaining_energy_wh = 504.0 * (soc / 100.0)
        # Endurance to 20% failsafe reserve
        reserve_soc = 20.0
        usable_wh = max(0.0, 504.0 * ((soc - reserve_soc) / 100.0))
        endurance_h = round(usable_wh / max(20.0, power_w), 1)

        # Depth dynamics around target depth
        base_depth = scenario["target_depth_m"]
        depth = round(base_depth + 0.3 * math.sin(t * 0.08) + 0.15 * math.cos(t * 0.03), 2)
        speed = round(0.71 + 0.06 * math.sin(t * 0.04), 2)

        # Lawnmower pattern trajectory in local coordinate frame (metres East, North)
        # Leg index for lawnmower (turns every ~400 seconds)
        leg_period = 380
        leg = t // leg_period
        leg_progress = (t % leg_period) / leg_period
        
        # Lawnmower path: East-West sweeps with North stepping
        if leg % 2 == 0:
            x_m = round(80.0 + leg_progress * 500.0, 1)
            heading_deg = 88.0 + 3.0 * math.sin(t * 0.1)
        else:
            x_m = round(580.0 - leg_progress * 500.0, 1)
            heading_deg = 268.0 + 3.0 * math.sin(t * 0.1)
        
        y_m = round(60.0 + (leg * 45.0) + 10.0 * math.sin(leg_progress * math.pi), 1)
        
        # Small pitch and roll oscillations
        pitch_deg = round(0.3 * math.sin(t * 0.15), 1)
        roll_deg = round(0.4 * math.cos(t * 0.12), 1)

        # Navigation uncertainty grows with time submerged (EKF dead-reckoning)
        uncertainty_1sigma = round(2.0 + 0.0018 * t, 1)

        # Failsafe state handling
        if soc <= 20.0:
            if depth > 1.0:
                self.failsafe_state = "LOW_BATT_ASCENT"
            else:
                self.failsafe_state = "SATCOM_TX"
        elif self.active_scenario_id == "AUSS-SIM-003" and t > 2400:
            self.failsafe_state = "LOW_BATT_ASCENT"
        else:
            self.failsafe_state = "NOMINAL"

        # Time formatting
        hours = t // 3600
        mins = (t % 3600) // 60
        secs = t % 60
        elapsed_str = f"T+{hours:02d}:{mins:02d}:{secs:02d}"

        tot_h = total_t // 3600
        tot_m = (total_t % 3600) // 60
        tot_s = total_t % 60
        total_str = f"{tot_h:02d}:{tot_m:02d}:{tot_s:02d}"

        return {
            "scenario": {
                "id": self.active_scenario_id,
                "name": scenario["name"],
                "description": scenario["description"],
                "total_duration_s": total_t,
                "total_formatted": total_str,
            },
            "playback": {
                "is_running": self.is_running,
                "speed": self.simulation_speed,
                "elapsed_s": t,
                "elapsed_formatted": elapsed_str,
                "progress_pct": progress_pct,
            },
            "vehicle": {
                "id": "AUSS-01",
                "mission_id": self.active_scenario_id,
                "mode": "AUTONOMOUS",
                "shore_link": "ONLINE",
                "shore_link_latency_s": 50,
                "data_source": "SIMULATED",
                "failsafe_state": self.failsafe_state,
                "active_waypoint": f"WP{self.active_waypoint_index + 1} of {scenario['waypoints']}",
                "phase": f"mission · WP{self.active_waypoint_index + 1}",
                "elapsed_time": elapsed_str,
            },
            "navigation": {
                "depth_m": depth,
                "speed_mps": speed,
                "heading_deg": round(heading_deg, 1),
                "pitch_deg": pitch_deg,
                "roll_deg": roll_deg,
                "x_m": x_m,
                "y_m": y_m,
                "latitude": None, # None because local odometry frame; no geodetic ref claimed
                "longitude": None,
                "uncertainty_1sigma_m": uncertainty_1sigma,
                "uncertainty_status": "DEGRADING" if uncertainty_1sigma > 8.0 else "NOMINAL",
                "source": "EKF dead reckoning",
                "dvl_status": "BOTTOM LOCK",
                "imu_status": "SIM OK",
                "pressure_sensor_status": "SIM OK",
            },
            "power": {
                "battery_soc_pct": round(soc, 1),
                "battery_v": round(voltage, 2),
                "battery_a": round(current_a, 2),
                "power_w": round(power_w, 1),
                "remaining_energy_wh": round(remaining_energy_wh, 1),
                "est_endurance_h": endurance_h,
                "charging_status": "DISCHARGING",
                "battery_temp_status": "NOT INSTRUMENTED", # Honest: not instrumented in BOM
            },
            "surveillance": {
                "sonar_fls": "SIM OK",
                "optical_camera": "SIM FEED",
                "thermal_camera": "PROPOSED", # Honest: proposed / not installed
                "dvl": "BOTTOM LOCK",
                "imu": "SIM OK",
                "pressure_depth": "SIM OK",
                "communications": "ACOUSTIC UP",
                "threat_detections_unverified": 4,
            },
            "health": {
                "jetson_temp_c": 58,
                "teensy_heartbeat": "OK (sim)",
                "imu_heartbeat": "OK (sim)",
                "dvl_bottom_lock": True,
                "storage_used_pct": 42.4,
                "leak_probe_nose": False,
                "leak_probe_hull": False,
            }
        }

# Global singleton
simulation_engine = SimulationEngine()
