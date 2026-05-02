import random

class VirtualSensorEngine:
    """Derives standardized noisy sensor data from the simulation state."""
    
    def __init__(self):
        # Believable, controlled noise factors (percentage-based)
        self.noise_factors = {
            "rpm": 0.001,           # 0.1% jitter
            "speed": 0.005,         # 0.5% jitter
            "flow": 0.01,           # 1.0% jitter
            "temp": 0.005,          # 0.5% jitter
            "wind": 0.015,          # 1.5% jitter
            "wave": 0.02,           # 2.0% jitter
            "gps": 0.00002          # Micro-jitter for Lat/Lon
        }

    def _add_noise(self, value, factor):
        """Helper to apply controlled variation."""
        if value == 0: return 0.0
        return value + (value * random.uniform(-factor, factor))

    def get_sensor_snapshot(self, world_state):
        ship = world_state['ship']
        env = world_state['environment']
        voyage = world_state['voyage']

        return {
            # Standardized Sensor Mapping
            "engine_rpm_sensor": round(self._add_noise(ship['engine_rpm'], self.noise_factors['rpm']), 1),
            "fuel_flow_sensor": round(self._add_noise(ship['fuel_rate_lph'], self.noise_factors['flow']), 2),
            "engine_temp_sensor": round(self._add_noise(ship['engine_temp_c'], self.noise_factors['temp']), 2),
            "speed_sensor": round(self._add_noise(ship['speed_knots'], self.noise_factors['speed']), 2),
            "gps_sensor": [
                round(self._add_noise(voyage['current_lat'], self.noise_factors['gps']), 5),
                round(self._add_noise(voyage['current_lon'], self.noise_factors['gps']), 5)
            ],
            "heading_sensor": round(ship['heading_deg'], 1),
            "wind_speed_sensor": round(self._add_noise(env['wind_speed_kmh'], self.noise_factors['wind']), 1),
            "wave_intensity_sensor": round(self._add_noise(env['wave_intensity'], self.noise_factors['wave']), 3),
            "sea_resistance_sensor": env['sea_resistance_score'],
            "weather_status_sensor": env['weather_type'],
            "cargo_load_sensor": ship['cargo_load_percent'],
            "fuel_efficiency_sensor": round(ship['fuel_efficiency_km_per_l'], 4)
        }

    def get_sensor_status(self):
        """Returns the health status of simulated hardware."""
        return {
            "propulsion_sensors": "active",
            "navigation_system": "active",
            "environment_station": "active",
            "fuel_management_iot": "active"
        }
