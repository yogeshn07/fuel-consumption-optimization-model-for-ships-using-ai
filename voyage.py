class Voyage:
    """Manages the voyage progress and GPS simulation."""
    def __init__(self, config):
        self.source = config.SOURCE_COORDS
        self.destination = config.DEST_COORDS
        self.total_distance_km = config.TOTAL_DISTANCE_KM
        self.distance_remaining_km = config.TOTAL_DISTANCE_KM
        self.trip_progress_percent = 0.0
        self.current_lat, self.current_lon = config.SOURCE_COORDS
        self.eta_hours = 0.0

    def update(self, speed_knots, delta_time_hrs):
        # 1 knot = 1.852 km/h
        speed_kmh = speed_knots * 1.852
        distance_covered = speed_kmh * delta_time_hrs
        
        self.distance_remaining_km = max(0.0, self.distance_remaining_km - distance_covered)
        self.trip_progress_percent = ((self.total_distance_km - self.distance_remaining_km) / self.total_distance_km) * 100
        
        # Linear Interpolation
        ratio = self.trip_progress_percent / 100.0
        self.current_lat = self.source[0] + (self.destination[0] - self.source[0]) * ratio
        self.current_lon = self.source[1] + (self.destination[1] - self.source[1]) * ratio

        if speed_kmh > 0:
            self.eta_hours = self.distance_remaining_km / speed_kmh
        else:
            self.eta_hours = 0.0

    def get_eta_formatted(self):
        hours = int(self.eta_hours)
        minutes = int((self.eta_hours - hours) * 60)
        return f"{hours}h {minutes}m"

    def get_state(self):
        return {
            "current_lat": round(self.current_lat, 5),
            "current_lon": round(self.current_lon, 5),
            "distance_remaining_km": round(self.distance_remaining_km, 2),
            "trip_progress_percent": round(self.trip_progress_percent, 2),
            "eta_formatted": self.get_eta_formatted()
        }
