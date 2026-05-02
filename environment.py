import random

class Environment:
    """Manages the evolving marine environment conditions with gradual transitions."""
    def __init__(self, config):
        # Current State
        self.wind_speed_kmh = config.BASE_WIND_SPEED
        self.wave_intensity = max(0.0, min(1.0, config.BASE_WAVE_INTENSITY))
        self.ocean_current_factor = 0.1
        
        # Target States (Toggles influence these)
        self.target_wind = config.BASE_WIND_SPEED
        self.target_waves = config.BASE_WAVE_INTENSITY
        self.target_current = 0.1
        
        self.sea_resistance_score = 0.0
        self.weather_type = "Clear"
        self.update_sea_resistance()

    def set_targets(self, wind=None, waves=None, current=None):
        if wind is not None: self.target_wind = wind
        if waves is not None: self.target_waves = waves
        if current is not None: self.target_current = current

    def update(self):
        # Instant transition for demo responsiveness
        self.wind_speed_kmh = self.target_wind
        self.wave_intensity = self.target_waves
        self.ocean_current_factor = self.target_current
        
        # Calculate resistance
        self.sea_resistance_score = (self.wind_speed_kmh / 100.0) + (self.wave_intensity * 0.5)
        self.wave_intensity = max(0.0, min(1.0, self.wave_intensity + random.uniform(-0.005, 0.005)))
        
        self.update_weather_type()
        self.update_sea_resistance()

    def update_weather_type(self):
        if self.wind_speed_kmh < 15: self.weather_type = "Calm"
        elif self.wind_speed_kmh < 35: self.weather_type = "Moderate"
        elif self.wind_speed_kmh < 60: self.weather_type = "Windy"
        else: self.weather_type = "Stormy"

    def update_sea_resistance(self):
        # Resistance scales with wind and waves
        wind_effect = (self.wind_speed_kmh / 100) * 0.5
        wave_effect = self.wave_intensity * 0.6
        current_effect = self.ocean_current_factor * 0.3 # Can be negative (assist) or positive (resistance)
        self.sea_resistance_score = max(0.05, wind_effect + wave_effect + current_effect)

    def get_state(self):
        return {
            "weather_type": self.weather_type,
            "wind_speed_kmh": round(self.wind_speed_kmh, 2),
            "wave_intensity": round(self.wave_intensity, 3),
            "ocean_current_factor": round(self.ocean_current_factor, 2),
            "sea_resistance_score": round(self.sea_resistance_score, 4)
        }
