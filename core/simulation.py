"""Simulation class controlling the discrete-time energy balance loop."""
from typing import List
from math import radians
from config import config
from core.energy_balance import calc_solar_input, calc_total_consumption
from core.results import Results


class Simulation:
    """
    Run a solar car range simulation.
    The simulation uses configuration from the config manager.
    """

    def __init__(self) -> None:
        cfg = config.get_config()
        
        self.dt = cfg["time_step_s"]
        self.speed = cfg["target_speed_kmh"] / 3.6  # convert to m/s
        self.slope = radians(cfg["slope_deg"])
        
        # energy in Wh
        initial_charge = cfg["initial_charge_pct"] / 100.0
        self.battery_energy_wh = cfg["battery_capacity_wh"] * initial_charge
        
        # Simulation limits
        self.max_time = cfg["max_simulation_time_h"] * 3600  # convert to seconds
        self.battery_limit = cfg["battery_capacity_wh"] * (cfg["battery_discharge_limit_pct"] / 100.0)
        
        # logs
        self.times_s: List[float] = []
        self.distances_m: List[float] = []
        self.battery_wh: List[float] = []
        self.solar_w: List[float] = []
        self.consumption_w: List[float] = []

    def run(self) -> Results:
        """
        Execute the simulation until battery depletion or time cap.
        Returns a Results object with logged arrays.
        """
        t = 0.0
        distance = 0.0
        cfg = config.get_config()

        while t < self.max_time and self.battery_energy_wh > self.battery_limit:
            # solar input (W)
            solar_power_w = calc_solar_input(cfg["solar_irradiance_w_m2"])

            # consumption (W)
            consumption_w = calc_total_consumption(self.speed, self.slope)

            net_power_w = solar_power_w - consumption_w

            # Apply regenerative braking if enabled and going downhill
            if self.slope < 0 and cfg.get("regenerative_braking_efficiency", 0) > 0:
                # Recover some of the potential energy when going downhill
                regen_power = abs(calc_total_consumption(self.speed, self.slope)) * cfg["regenerative_braking_efficiency"]
                net_power_w += regen_power

            # energy change over dt in Wh: (P_w * dt_s) / 3600
            delta_wh = net_power_w * (self.dt / 3600.0) * cfg["battery_efficiency"]

            # update battery
            self.battery_energy_wh += delta_wh

            # prevent battery exceeding capacity
            if self.battery_energy_wh > cfg["battery_capacity_wh"]:
                self.battery_energy_wh = cfg["battery_capacity_wh"]

            # log
            self.times_s.append(t)
            self.distances_m.append(distance)
            self.battery_wh.append(self.battery_energy_wh)
            self.solar_w.append(solar_power_w)
            self.consumption_w.append(consumption_w)

            # advance
            distance += self.speed * self.dt
            t += self.dt

            # safety: break if negative battery
            if self.battery_energy_wh <= 0:
                break

        results = Results(
            times_s=self.times_s,
            distance_m=self.distances_m,
            battery_wh=self.battery_wh,
            solar_w=self.solar_w,
            consumption_w=self.consumption_w,
        )

        return results