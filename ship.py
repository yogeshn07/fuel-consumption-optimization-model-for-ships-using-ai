class Ship:
    """Manages the ship logic, fuel consumption, and performance using a state-based physics model."""
    def __init__(self, config):
        self.throttle_percent = max(0.0, min(100.0, config.INITIAL_THROTTLE))
        self.cargo_load_percent = config.INITIAL_CARGO_LOAD
        
        # Fuel Tracking
        self.fuel_capacity_liters = config.FUEL_CAPACITY_LITERS
        self.fuel_used_liters = 0.0
        self.fuel_remaining_liters = config.FUEL_CAPACITY_LITERS
        self.fuel_tank_percent = 100.0
        
        # New State Variables
        self.engine_temp_c = config.INITIAL_ENGINE_TEMP
        self.engine_efficiency = 1.0  # 1.0 = 100%
        self.heading_deviation = 0.0
        self.engine_rpm = 0
        self.speed_knots = 0.0
        self.fuel_rate_lph = 0.0
        self.fuel_efficiency_km_per_l = 0.0
        self.heading_deg = 285.0

    def update(self, env, delta_time_hrs):
        # 1. RPM Calculation (Based on throttle)
        self.engine_rpm = 600 + (self.throttle_percent * 20)
        
        # 2. Non-Linear Speed (Clamped)
        # Speed is affected by throttle but hindered by environment resistance
        # knots ∝ (throttle / load) - resistance
        base_speed_potential = (self.throttle_percent * 0.25)
        load_penalty = (self.cargo_load_percent / 100.0) * 0.15
        resistance_loss = env.sea_resistance_score * 15.0
        
        self.speed_knots = max(0.0, base_speed_potential - load_penalty - resistance_loss)

        # 3. Non-Linear Fuel Rate (LPH)
        # fuel_rate ∝ (speed^2.5 * resistance) / efficiency
        # Using 2.5 instead of 3 for a balanced simulation curve
        base_burn = 0.04 * (self.speed_knots ** 2.5) 
        cargo_factor = 1.0 + (self.cargo_load_percent / 100.0) * 0.5
        resistance_factor = 1.0 + (env.sea_resistance_score * 2.0)
        
        # Efficiency penalty: 1.0 is perfect, lower is worse (burns more)
        efficiency_penalty = 1.0 / max(0.1, self.engine_efficiency)
        
        self.fuel_rate_lph = base_burn * cargo_factor * resistance_factor * efficiency_penalty
        self.fuel_rate_lph = max(5.0, self.fuel_rate_lph) # Idle burn

        # 4. Fuel Tracking Update
        consumed_this_tick = self.fuel_rate_lph * delta_time_hrs
        self.fuel_used_liters += consumed_this_tick
        self.fuel_remaining_liters = max(0.0, self.fuel_remaining_liters - consumed_this_tick)
        self.fuel_tank_percent = (self.fuel_remaining_liters / self.fuel_capacity_liters) * 100

        # 5. Engine Temp - Scales with RPM and Load, cooled by environment
        heat_gen = (self.engine_rpm / 1000) * (1.0 + self.cargo_load_percent/100) * 0.8
        cooling = 0.3
        self.engine_temp_c = max(35.0, min(120.0, self.engine_temp_c + (heat_gen - cooling)))

        # 6. Efficiency Calculation
        speed_kmh = self.speed_knots * 1.852
        if self.fuel_rate_lph > 0:
            self.fuel_efficiency_km_per_l = speed_kmh / self.fuel_rate_lph
        else:
            self.fuel_efficiency_km_per_l = 0.0

    def get_state(self):
        return {
            "throttle_percent": round(self.throttle_percent, 2),
            "engine_rpm": int(self.engine_rpm),
            "speed_knots": round(self.speed_knots, 2),
            "fuel_rate_lph": round(self.fuel_rate_lph, 2),
            "fuel_used_liters": round(self.fuel_used_liters, 2),
            "fuel_remaining_liters": round(self.fuel_remaining_liters, 2),
            "fuel_tank_percent": round(self.fuel_tank_percent, 4),
            "fuel_efficiency_km_per_l": round(self.fuel_efficiency_km_per_l, 4),
            "engine_temp_c": round(self.engine_temp_c, 2),
            "engine_efficiency": round(self.engine_efficiency, 2),
            "heading_deg": round(self.heading_deg, 1),
            "cargo_load_percent": round(self.cargo_load_percent, 2)
        }
