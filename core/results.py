"""Result container and plotting utilities for the simulation."""
from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass
class Results:
    times_s: List[float]
    distance_m: List[float]
    battery_wh: List[float]
    solar_w: List[float]
    consumption_w: List[float]

    @property
    def total_distance_m(self) -> float:
        return self.distance_m[-1] if self.distance_m else 0.0

    def to_dict(self) -> Dict[str, Any]:
        """Convert results to a dictionary format."""
        return {
            "summary": {
                "total_distance_km": self.total_distance_m / 1000.0,
                "simulation_time_h": self.times_s[-1] / 3600 if self.times_s else 0,
                "average_speed_kmh": (self.total_distance_m / 1000.0) / (self.times_s[-1] / 3600) if self.times_s else 0,
                "average_consumption_kw": sum(self.consumption_w) / len(self.consumption_w) / 1000 if self.consumption_w else 0,
                "average_solar_input_kw": sum(self.solar_w) / len(self.solar_w) / 1000 if self.solar_w else 0,
            },
            "time_series": {
                "times_s": self.times_s,
                "distances_m": self.distance_m,
                "battery_wh": self.battery_wh,
                "solar_w": self.solar_w,
                "consumption_w": self.consumption_w,
            }
        }

    def plot(self) -> None:
        """Simple plotting of distance and battery over time."""
        try:
            import matplotlib.pyplot as plt
        except Exception as exc:
            raise RuntimeError("matplotlib is required to plot results") from exc

        # Create figure with multiple subplots
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
        fig.suptitle("Solar Car Simulation Results")

        # Distance and Battery plot
        hours = [t/3600 for t in self.times_s]
        ax1.plot(hours, [d/1000.0 for d in self.distance_m], 'b-', label="Distance")
        ax1.set_xlabel("Time (hours)")
        ax1.set_ylabel("Distance (km)", color='b')
        ax1.tick_params(axis='y', labelcolor='b')

        ax1_twin = ax1.twinx()
        ax1_twin.plot(hours, self.battery_wh, 'r-', label="Battery")
        ax1_twin.set_ylabel("Battery Energy (Wh)", color='r')
        ax1_twin.tick_params(axis='y', labelcolor='r')

        # Power plot
        ax2.plot(hours, self.solar_w, 'g-', label="Solar Input")
        ax2.plot(hours, self.consumption_w, 'r-', label="Consumption")
        ax2.set_xlabel("Time (hours)")
        ax2.set_ylabel("Power (W)")
        ax2.legend()
        ax2.grid(True)

        fig.tight_layout()
        plt.show()