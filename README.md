# Solar car range simulation

Small modular Python project to estimate the range of a solar-powered car
using a discrete-time energy balance simulation.

Files
- `main.py` — entry point to run a demo simulation
- `config.py` — simulation constants and tunables
- `energy_balance.py` — physics-based power calculations
- `simulation.py` — Simulation class and main loop
- `results.py` — container for results and optional plotting

Usage

Run the demo:

```bash
python3 main.py
```

Notes
- Plotting requires `matplotlib`. The simulation runs without it; plotting is optional.
- All numeric constants live in `config.py`.
