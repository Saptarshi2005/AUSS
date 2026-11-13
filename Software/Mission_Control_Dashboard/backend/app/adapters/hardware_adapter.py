import abc
from typing import Dict, Any, Optional
from ..simulation.simulation_engine import simulation_engine

class HardwareAdapter(abc.ABC):
    @abc.abstractmethod
    async def connect(self) -> bool:
        pass

    @abc.abstractmethod
    async def disconnect(self) -> None:
        pass

    @abc.abstractmethod
    async def read_telemetry(self) -> Dict[str, Any]:
        pass

    @abc.abstractmethod
    async def send_command(self, command: str, params: Dict[str, Any], operator_role: str) -> Dict[str, Any]:
        pass

    @abc.abstractmethod
    def is_connected(self) -> bool:
        pass

    @abc.abstractmethod
    def get_adapter_type(self) -> str:
        pass

class SimulationAdapter(HardwareAdapter):
    def __init__(self):
        self._connected = True

    async def connect(self) -> bool:
        self._connected = True
        return True

    async def disconnect(self) -> None:
        self._connected = False

    async def read_telemetry(self) -> Dict[str, Any]:
        return simulation_engine.get_current_state()

    async def send_command(self, command: str, params: Dict[str, Any], operator_role: str) -> Dict[str, Any]:
        # Safety rule: simulation mode rejects physical commands
        if command in ["EMERGENCY_BLOW", "MOTOR_PWM_OVERRIDE", "PUMP_VALVE_ACTUATE"]:
            return {
                "success": False,
                "error": "SAFETY INTERLOCK: Physical actuator commands are disabled in SIMULATION mode.",
                "status": "COMMAND_BLOCKED"
            }
        
        # Virtual simulation commands (abort, loiter, waypoint reload)
        if command == "ABORT_MISSION":
            simulation_engine.failsafe_state = "LOW_BATT_ASCENT"
            return {"success": True, "message": "Simulation mission aborted. Vehicle commanding ascent."}
        elif command == "SET_FAILSAFE_STATE":
            state = params.get("state", "NOMINAL")
            simulation_engine.failsafe_state = state
            return {"success": True, "message": f"Simulation failsafe state set to {state}."}

        return {"success": True, "message": f"Simulated command {command} acknowledged."}

    def is_connected(self) -> bool:
        return self._connected

    def get_adapter_type(self) -> str:
        return "SIMULATION"

class SerialHardwareAdapter(HardwareAdapter):
    def __init__(self, port: str = "/dev/cu.usbmodem1101", baudrate: int = 115200):
        self.port = port
        self.baudrate = baudrate
        self._connected = False

    async def connect(self) -> bool:
        # In real test with Teensy 4.1, attempts serial handshake
        # For now, safely handles missing hardware
        self._connected = False
        return False

    async def disconnect(self) -> None:
        self._connected = False

    async def read_telemetry(self) -> Dict[str, Any]:
        if not self._connected:
            return {
                "status": "AWAITING_INTEGRATION",
                "error": f"Serial port {self.port} not connected. Check Teensy 4.1 USB cable.",
                "data_source": "OFFLINE"
            }
        return {}

    async def send_command(self, command: str, params: Dict[str, Any], operator_role: str) -> Dict[str, Any]:
        if operator_role != "COMMAND_OFFICER":
            return {"success": False, "error": "UNAUTHORIZED: Requires COMMAND_OFFICER privilege."}
        if not self._connected:
            return {"success": False, "error": "Hardware not connected."}
        return {"success": False, "error": "Serial hardware loop pending live validation."}

    def is_connected(self) -> bool:
        return self._connected

    def get_adapter_type(self) -> str:
        return "SERIAL_TEENSY"

class ROS2BridgeAdapter(HardwareAdapter):
    def __init__(self, endpoint_url: str = "ws://localhost:9090"):
        self.endpoint_url = endpoint_url
        self._connected = False

    async def connect(self) -> bool:
        self._connected = False
        return False

    async def disconnect(self) -> None:
        self._connected = False

    async def read_telemetry(self) -> Dict[str, Any]:
        return {"status": "DISCONNECTED", "data_source": "OFFLINE"}

    async def send_command(self, command: str, params: Dict[str, Any], operator_role: str) -> Dict[str, Any]:
        return {"success": False, "error": "ROS 2 Web Bridge not reachable."}

    def is_connected(self) -> bool:
        return self._connected

    def get_adapter_type(self) -> str:
        return "ROS2_BRIDGE"

class AdapterManager:
    def __init__(self):
        self.adapters = {
            "SIMULATION": SimulationAdapter(),
            "SERIAL_TEENSY": SerialHardwareAdapter(),
            "ROS2_BRIDGE": ROS2BridgeAdapter(),
        }
        self.active_adapter_key = "SIMULATION"

    def get_active(self) -> HardwareAdapter:
        return self.adapters.get(self.active_adapter_key, self.adapters["SIMULATION"])

    def set_active(self, key: str) -> bool:
        if key in self.adapters:
            self.active_adapter_key = key
            return True
        return False

adapter_manager = AdapterManager()
