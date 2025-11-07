"""Simulation class controlling the discrete-time energy balance loop."""
from typing import List

import config
import energy_balance
from results import Results


class Simulation:
    """Run a simple solar car range simulation.

    The simulation runs a fixed cruise speed and flat slope by default.
    """

    def __init__(self) -> None:
        self.dt = config.DT
        self.speed = config.CRUISE_SPEED_M_S
        self.slope = config.SLOPE_RAD

        # energy in Wh
        self.battery_energy_wh = config.BATTERY_CAPACITY_WH

        # logs
        self.times_s: List[float] = []
        self.distances_m: List[float] = []
        self.battery_wh: List[float] = []
        self.solar_w: List[float] = []
        self.consumption_w: List[float] = []

    def run(self) -> Results:
        """Execute the simulation until battery depletion or time cap.

        Returns a Results object with logged arrays.
        """
        t = 0.0
        distance = 0.0

        # while t < config.MAX_SIMULATION_TIME_S and self.battery_energy_wh > config.BATTERY_DISCHARGE_LIMIT_WH:
        # solar input (W)
        solar_power_w = energy_balance.calc_solar_input(config.SOLAR_IRRADIANCE_W_M2)

        # consumption (W)
        consumption_w = energy_balance.calc_total_consumption(self.speed, self.slope)

        net_power_w = solar_power_w - consumption_w

        # energy change over dt in Wh: (P_w * dt_s) / 3600
        delta_wh = net_power_w * (self.dt / 3600.0) * config.BATTERY_EFFICIENCY

        # update battery
        self.battery_energy_wh += delta_wh

        # prevent battery exceeding capacity
        if self.battery_energy_wh > config.BATTERY_CAPACITY_WH:
            self.battery_energy_wh = config.BATTERY_CAPACITY_WH

        # log
        self.times_s.append(t)
        self.distances_m.append(distance)
        self.battery_wh.append(self.battery_energy_wh)
        self.solar_w.append(solar_power_w)
        self.consumption_w.append(consumption_w)

        # advance
        distance += self.speed * self.dt
        t += self.dt

        # safety: break if negative battery by a lot
        if self.battery_energy_wh <= 0:
            print('nothing')
            #break

        results = Results(
            times_s=self.times_s,
            distance_m=self.distances_m,
            battery_wh=self.battery_wh,
            solar_w=self.solar_w,
            consumption_w=self.consumption_w,
        )

        return results
