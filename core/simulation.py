"""Simulation class controlling the discrete-time energy balance loop."""
from typing import List
from math import radians
from config import config
from core.energy_balance import calc_solar_input, calc_total_consumption
from core.results import Results
from core.drivecycle import load_cycle_from_presets_ref, DriveCycle


class Simulation:
    """
    Run a solar car range simulation.
    The simulation uses configuration from the config manager.
    """

    def __init__(self) -> None:
        cfg = config.get_config()

        print(cfg)
        self.dt = cfg["time_step_s"]
        self.slope = radians(cfg.get("slope_deg", 0.0))

        # Drive mode: either constant speed or cycle
        self.drive_mode = cfg.get("drivecycle_type")
        self.drivecycle: DriveCycle | None = None

        if self.drive_mode == "constant":
            # target_speed_kmh expected in config for constant mode
            self.speed = cfg.get("target_speed_kmh", 0.0) / 3.6  # convert to m/s
            self.accel = cfg.get("acceleration_m_s2", 0.0)
        elif self.drive_mode == "cycle":
            # expect relative ref like 'drivecycles/WLTP.csv'
            ref = cfg.get("drivecycle_ref")
            if not ref:
                raise ValueError("Drivecycle mode selected but no 'drivecycle_ref' provided in config")
            self.drivecycle = load_cycle_from_presets_ref(ref)
            # initial values from cycle at t=0
            v0, a0 = self.drivecycle.sample(0.0)
            self.speed = v0
            self.accel = a0
        else:
            raise ValueError(f"Unknown drive mode: {self.drive_mode}")
        
        # energy in Wh
        available_capacity_pct = cfg["available_capacity_pct"] / 100.0
        self.battery_energy_wh = cfg["battery_capacity_wh"] * available_capacity_pct
        
        # Simulation limits
        self.max_time = cfg["max_simulation_time_h"] * 3600  # convert to seconds
        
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

        while t < self.max_time and self.battery_energy_wh > 0:
            # solar input (W)
            solar_power_w = calc_solar_input(cfg["solar_irradiance_w_m2"])

            # get current speed and accel (depending on mode)
            if self.drive_mode == "cycle" and self.drivecycle is not None:
                speed_m_s, accel_m_s2 = self.drivecycle.sample(t)
            else:
                speed_m_s = self.speed
                accel_m_s2 = self.accel

            # consumption (W)
            consumption_w = calc_total_consumption(speed_m_s, self.slope, accel_m_s2)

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

            # advance distance using current speed
            distance += speed_m_s * self.dt
            t += self.dt

            # end with negative battery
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