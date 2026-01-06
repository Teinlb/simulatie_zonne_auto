"""Drive cycle loader and sampler.

Supports simple CSV files with three columns per row: time (s), speed (m/s), accel (m/s2).
Provides a DriveCycle class that can be sampled at arbitrary times using linear
interpolation between points.
"""
from pathlib import Path
from typing import List, Tuple
import csv


class DriveCycle:
    def __init__(self, times_s: List[float], speeds_m_s: List[float], accels_m_s2: List[float]):
        if len(times_s) != len(speeds_m_s) or len(times_s) != len(accels_m_s2):
            raise ValueError("DriveCycle arrays must be same length")
        if not times_s:
            raise ValueError("DriveCycle must contain at least one sample")

        self.times = times_s
        self.speeds = speeds_m_s
        self.accels = accels_m_s2
        self.duration = times_s[-1]

    def sample(self, t: float) -> Tuple[float, float]:
        """Return (speed_m_s, accel_m_s2) at time t (seconds).

        If t is outside the defined range, the first/last sample is returned.
        Linear interpolation is used between samples.
        """
        if t <= self.times[0]:
            return self.speeds[0], self.accels[0]
        if t >= self.times[-1]:
            return self.speeds[-1], self.accels[-1]

        # find interval
        for i in range(len(self.times) - 1):
            t0 = self.times[i]
            t1 = self.times[i + 1]
            if t0 <= t <= t1:
                if t1 == t0:
                    return self.speeds[i], self.accels[i]
                alpha = (t - t0) / (t1 - t0)
                v = self.speeds[i] + alpha * (self.speeds[i + 1] - self.speeds[i])
                a = self.accels[i] + alpha * (self.accels[i + 1] - self.accels[i])
                return v, a

        # fallback (shouldn't get here)
        return self.speeds[-1], self.accels[-1]


def load_cycle_from_presets_ref(file_ref: str) -> DriveCycle:
    """Load a CSV cycle referenced from `presets/<file_ref>`.

    The file is expected to be a CSV with three columns per row: t, v, a.
    - `t` should be time in seconds (float)
    - `v` should be speed in m/s (float)
    - `a` should be acceleration in m/s2 (float)

    Returns a DriveCycle instance.
    """
    repo_root = Path(__file__).parent.parent
    presets_dir = repo_root / "presets"
    file_path = presets_dir / file_ref

    if not file_path.exists():
        raise FileNotFoundError(f"Drivecycle file not found: {file_path}")

    times = []
    speeds = []
    accels = []

    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            # Skip header if non-numeric in first column
            try:
                t = float(row[0])
                v = float(row[1])
                a = float(row[2])
            except Exception:
                # try to skip header or malformed rows
                continue

            times.append(t)
            speeds.append(v)
            accels.append(a)

    if not times:
        raise ValueError(f"No valid samples found in drivecycle file: {file_path}")

    return DriveCycle(times, speeds, accels)
