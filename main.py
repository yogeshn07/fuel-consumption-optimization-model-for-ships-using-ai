import time
import os
import config
from ship import Ship
from environment import Environment
from voyage import Voyage
from sensors import VirtualSensorEngine
from telemetry import TelemetryBuilder

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Initialize Core Engines (Day 1)
    vessel = Ship(config)
    env = Environment(config)
    trip = Voyage(config)
    
    # Initialize IoT Layers (Day 2)
    sensor_engine = VirtualSensorEngine()
    telemetry_hub = TelemetryBuilder(vessel_id="VIRTUAL-SHIP-01")

    simulation_tick = 0
    delta_time_hrs = config.UPDATE_INTERVAL / 3600.0

    try:
        while True:
            # 1. Physical Update
            simulation_tick += 1
            env.update()
            vessel.update(env, delta_time_hrs)
            trip.update(vessel.speed_knots, delta_time_hrs)

            # 2. Extract World State (Ground Truth)
            world_state = {
                "tick": simulation_tick,
                "ship": vessel.get_state(),
                "environment": env.get_state(),
                "voyage": trip.get_state()
            }

            # 3. Derive Sensor Observations
            sensors = sensor_engine.get_sensor_snapshot(world_state)

            # 4. Package Telemetry
            telemetry_packet = telemetry_hub.create_packet(simulation_tick, world_state, sensors)

            # 5. Render to Terminal
            clear_console()
            print(f"--- VIRTUAL SHIP SYSTEM | TICK: {simulation_tick} ---")
            print("=" * 65)
            
            # Diagnostic HUD
            print(f"[HUD] SPEED (KTS) | Internal: {world_state['ship']['speed_knots']:>5} | Sensor: {sensors['speed_sensor']:>5}")
            print(f"[HUD] RPM         | Internal: {world_state['ship']['engine_rpm']:>5} | Sensor: {sensors['engine_rpm_sensor']:>5}")
            print("-" * 65)

            # Standardized IoT Stream
            print("[TELEMETRY PAYLOAD (JSON)]")
            print(telemetry_hub.to_pretty_json(telemetry_packet))
            print("=" * 65)
            print("  Simulation Active. Press Ctrl+C to stop.")

            time.sleep(config.UPDATE_INTERVAL)

    except KeyboardInterrupt:
        print("\nSimulation stopped.")

if __name__ == "__main__":
    main()
