"""Entry point for the solar car range simulation.

This module runs a simple simulation using the Simulation class and prints
the estimated range. The project is modularized into config.py,
energy_balance.py, simulation.py and results.py.

Run this file directly to execute a demonstration simulation.
"""

from simulation import Simulation
from results import Results


def main() -> None:
	"""Run a default simulation and print the estimated range."""
	sim = Simulation()
	results = sim.run()

	total_km = results.total_distance_m / 1000.0
	print(f"Simulation finished. Estimated range: {total_km:.2f} km")

	# Optionally show simple plots if matplotlib is available
	try:
		results.plot()
	except Exception:
		# Plotting is optional; ignore errors in headless environments
		pass


if __name__ == "__main__":
	main()
