"""Result container and plotting utilities for the simulation."""
from dataclasses import dataclass
from typing import List

# Import matplotlib lazily inside plot() to avoid hard dependency at import-time.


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

    def plot(self) -> None:
        """Simple plotting of distance and battery over time."""
        try:
            import matplotlib.pyplot as plt
        except Exception as exc:  # pragma: no cover - fallback when matplotlib unavailable
            raise RuntimeError("matplotlib is required to plot results") from exc

        fig, ax1 = plt.subplots(figsize=(8, 4))
        ax1.plot(self.times_s, [d / 1000.0 for d in self.distance_m], label="Distance (km)")
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Distance (km)")

        ax2 = ax1.twinx()
        ax2.plot(self.times_s, self.battery_wh, color="tab:orange", label="Battery (Wh)")
        ax2.set_ylabel("Battery (Wh)")

        fig.tight_layout()
        plt.title("Simulation Results")
        ax1.legend(loc="upper left")
        ax2.legend(loc="upper right")
        plt.show()
