import json
from datetime import datetime

class TelemetryBuilder:
    """Constructs a clean, grouped telemetry payload for external consumption."""
    
    def __init__(self, vessel_id="SHIP-01"):
        self.vessel_id = vessel_id

    def create_packet(self, tick, world_state, sensors):
        """Builds the final structured telemetry dictionary."""
        
        # Consistent grouping as requested
        return {
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "telemetry_packet_id": f"pkt_{tick}",
                "simulation_tick": tick,
                "vessel_id": self.vessel_id
            },
            "ship_state": world_state['ship'],
            "environment": world_state['environment'],
            "voyage": world_state['voyage'],
            "sensors": sensors,
            "sensor_status": {
                "engine_rpm_sensor": "active",
                "fuel_flow_sensor": "active",
                "gps_sensor": "active",
                "environment_sensors": "active",
                "load_sensors": "active"
            }
        }

    def to_pretty_json(self, packet):
        """Pretty-prints the telemetry for terminal visibility."""
        return json.dumps(packet, indent=2)
