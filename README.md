# Solar Car Simulation - Usage Guide

## Overview

The Solar Car Simulation is a discrete-time energy balance model that simulates the range and performance of a solar-powered vehicle. It provides both a command-line interface (CLI) and a REST API for running simulations with customizable parameters.

## Quick Start

### Prerequisites

- Python 3.12+
- Virtual environment created and activated

### Installation

1. **Install dependencies:**
   ```bash
   pip install flask flask-cors matplotlib
   ```

2. **Verify installation:**
   ```bash
   python -c "import flask; print('Flask installed successfully')"
   ```

---

## Running the Application

### Option 1: CLI (Command Line Interface)

Run simulations directly from the command line:

```bash
python main.py [options]
```

#### CLI Examples

**Basic simulation with default parameters:**
```bash
python main.py
```

**Specify speed and slope:**
```bash
python main.py --speed 100 --slope 0
```

**Use a predefined profile (solar_race, standard, or performance):**
```bash
python main.py --profile solar_race
```

**Load profile and override some parameters:**
```bash
python main.py --profile solar_race --speed 80 --battery 100
```

**Include wind effects and show plots:**
```bash
python main.py --speed 90 --wind-speed 5 --wind-dir 180 --plot
```

#### CLI Parameters

| Parameter | Type | Range | Default | Description |
|-----------|------|-------|---------|-------------|
| `--profile` | choice | standard, solar_race, performance | - | Load a predefined configuration profile |
| `--speed` | float | 0-200 | 100 | Target speed in km/h |
| `--slope` | float | -45 to 45 | 0 | Road slope in degrees |
| `--battery` | float | 0-100 | 100 | Initial battery charge percentage |
| `--solar` | float | 0-1500 | 1000 | Solar irradiance in W/m² |
| `--temp` | float | -20 to 50 | 25 | Ambient temperature in °C |
| `--wind-speed` | float | 0-30 | 0 | Wind speed in m/s |
| `--wind-dir` | float | 0-360 | 0 | Wind direction in degrees |
| `--plot` | flag | - | - | Display plots of simulation results |

#### CLI Output Example

```
Simulation Results:
Total distance: 876.5 km
Simulation time: 12.5 hours
Final battery: 15.3%
Average speed: 90.0 km/h
Average consumption: 12.45 kW
Average solar input: 0.88 kW
```

---

### Option 2: REST API Server

Start the Flask server to access the simulation via HTTP requests:

```bash
python server.py
```

The server will start on `http://localhost:5000`

---

## API Endpoints

### 1. Get Configuration
**Endpoint:** `GET /config`

Get all current simulation configuration parameters.

**Example:**
```bash
curl http://localhost:5000/config
```

**Response:**
```json
{
  "time_step_s": 1.0,
  "max_simulation_time_h": 24.0,
  "vehicle_mass_kg": 2238.0,
  "frontal_area_m2": 1.0,
  "drag_coefficient": 0.57,
  "rolling_resistance": 0.025,
  "target_speed_kmh": 100.0,
  "slope_deg": 0.0,
  "battery_capacity_wh": 85000.0,
  "solar_irradiance_w_m2": 1000.0,
  "initial_charge_pct": 100.0
}
```

---

### 2. List Available Profiles
**Endpoint:** `GET /config/profiles`

Get a list of available configuration profiles.

**Example:**
```bash
curl http://localhost:5000/config/profiles
```

**Response:**
```json
["standard", "solar_race", "performance"]
```

---

### 3. Load a Configuration Profile
**Endpoint:** `POST /config/profile/<name>`

Load a predefined configuration profile.

**Available Profiles:**

| Profile | Description | Key Features |
|---------|-------------|--------------|
| `standard` | Standard road car | 2000 kg mass, no solar panels, 75 kWh battery |
| `solar_race` | Competition solar car | 1500 kg, 4 m² solar panels, 45 kWh battery |
| `performance` | High-performance vehicle | 2500 kg, 100 kWh battery, 130 km/h target speed |

**Example:**
```bash
curl -X POST http://localhost:5000/config/profile/solar_race
```

**Response:**
```json
{
  "message": "Profile solar_race loaded successfully",
  "config": { /* full config object */ }
}
```

---

### 4. Update Configuration
**Endpoint:** `PUT /config`

Update configuration parameters. Only simulation-specific parameters can be updated:
- `target_speed_kmh`
- `slope_deg`
- `initial_charge_pct`
- `solar_irradiance_w_m2`
- `ambient_temperature_c`
- `wind_speed_ms`
- `wind_direction_deg`

**Example:**
```bash
curl -X PUT http://localhost:5000/config \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 90,
    "slope_deg": 0,
    "solar_irradiance_w_m2": 800
  }'
```

**Response:**
```json
{
  "message": "Configuration updated successfully",
  "config": { /* updated config object */ }
}
```

---

### 5. Run Simulation
**Endpoint:** `POST /simulate`

Run a simulation with the current configuration and optional parameter overrides.

**Query Parameters:**
- `include_details=true` - Include detailed time-series data (default: false)

**Example - Basic (summary only):**
```bash
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 90,
    "slope_deg": 0,
    "initial_charge_pct": 100
  }'
```

**Example - With detailed data:**
```bash
curl -X POST "http://localhost:5000/simulate?include_details=true" \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 90,
    "slope_deg": 5,
    "solar_irradiance_w_m2": 1000
  }'
```

**Response (Summary):**
```json
{
  "summary": {
    "total_distance": {
      "value": 876.5,
      "unit": "km"
    },
    "total_time": {
      "value": 12.5,
      "unit": "hours"
    },
    "average_speed": {
      "value": 90.0,
      "unit": "km/h"
    },
    "battery_status": {
      "initial": 100.0,
      "final": 15.3,
      "unit": "%"
    },
    "power_overview": {
      "average_consumption": {
        "value": 12.45,
        "unit": "kW"
      },
      "average_solar_input": {
        "value": 0.88,
        "unit": "kW"
      }
    }
  },
  "simulation_parameters": {
    "speed": {
      "value": 90.0,
      "unit": "km/h"
    },
    "slope": {
      "value": 0.0,
      "unit": "degrees"
    },
    "solar_irradiance": {
      "value": 1000.0,
      "unit": "W/m²"
    }
  }
}
```

**Response (With Details - includes additional time_series):**
```json
{
  "summary": { /* ... */ },
  "simulation_parameters": { /* ... */ },
  "time_series": {
    "times_h": [0.0, 0.083, 0.167, ...],
    "distances_km": [0.0, 7.5, 15.0, ...],
    "battery_pct": [100.0, 98.5, 97.1, ...],
    "solar_kw": [0.88, 0.88, 0.88, ...],
    "consumption_kw": [12.45, 12.45, 12.45, ...]
  }
}
```

---

## API Workflow Examples

### Example 1: Simple Simulation

```bash
# Load a profile
curl -X POST http://localhost:5000/config/profile/solar_race

# Run simulation
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{"target_speed_kmh": 80}'
```

### Example 2: Comparing Different Speeds

```bash
# Test at 60 km/h
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{"target_speed_kmh": 60}'

# Test at 90 km/h
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{"target_speed_kmh": 90}'

# Test at 120 km/h
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{"target_speed_kmh": 120}'
```

### Example 3: Environmental Factors

```bash
# Simulate on a hot, sunny day
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 90,
    "ambient_temperature_c": 35,
    "solar_irradiance_w_m2": 1200
  }'

# Simulate on a cold, cloudy day
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 90,
    "ambient_temperature_c": 5,
    "solar_irradiance_w_m2": 400
  }'
```

### Example 4: Terrain Effects

```bash
# Uphill scenario
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 80,
    "slope_deg": 5
  }'

# Downhill scenario (with regenerative braking)
curl -X POST http://localhost:5000/simulate \
  -H "Content-Type: application/json" \
  -d '{
    "target_speed_kmh": 80,
    "slope_deg": -3
  }'
```

---

## Configuration Parameters

### Vehicle Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `vehicle_mass_kg` | float | 500-5000 | kg | Total vehicle mass |
| `frontal_area_m2` | float | 0.5-5.0 | m² | Frontal area for drag calculation |
| `drag_coefficient` | float | 0.1-1.0 | - | Aerodynamic drag coefficient |
| `rolling_resistance` | float | 0.001-0.1 | - | Rolling resistance coefficient |

### Battery Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `battery_capacity_wh` | float | any | Wh | Total battery capacity |
| `battery_efficiency` | float | 0.5-1.0 | - | Charge/discharge efficiency |
| `battery_discharge_limit_pct` | float | 0-30 | % | Minimum charge percentage |
| `initial_charge_pct` | float | 0-100 | % | Starting battery charge |

### Solar Panel Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `panel_area_m2` | float | 0-10 | m² | Total solar panel area |
| `panel_efficiency` | float | 0.1-0.4 | - | Panel efficiency |
| `panel_temperature_coefficient` | float | -0.01 to 0 | - | Efficiency loss per °C above 25°C |

### Drive Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `target_speed_kmh` | float | 0-200 | km/h | Target cruising speed |
| `auxiliary_power_w` | float | 0-5000 | W | Constant auxiliary power draw |
| `drivetrain_efficiency` | float | 0.5-1.0 | - | Motor and drivetrain efficiency |
| `regenerative_braking_efficiency` | float | 0-1.0 | - | Energy recovery efficiency on downhill |

### Environment Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `slope_deg` | float | -45 to 45 | degrees | Road gradient |
| `solar_irradiance_w_m2` | float | 0-1500 | W/m² | Solar radiation intensity |
| `ambient_temperature_c` | float | -20 to 50 | °C | Ambient temperature |
| `wind_speed_ms` | float | 0-30 | m/s | Wind speed (if enabled) |
| `wind_direction_deg` | float | 0-360 | degrees | Wind direction (if enabled) |

### Simulation Parameters

| Parameter | Type | Range | Unit | Description |
|-----------|------|-------|------|-------------|
| `time_step_s` | float | 0.1-10 | s | Simulation time step |
| `max_simulation_time_h` | float | 1-168 | hours | Maximum simulation duration |

### Advanced Options

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `enable_thermal_model` | bool | false | Enable temperature effects on solar panels |
| `enable_wind_effects` | bool | false | Enable wind resistance modeling |

---

## Physics Model

The simulation uses a discrete-time energy balance model that calculates:

1. **Solar Input Power** (W)
   ```
   P_solar = Irradiance × Panel Area × Panel Efficiency × Temperature Factor
   ```

2. **Energy Consumption** (W)
   ```
   P_consumption = (P_drag + P_rolling + P_slope) / Drivetrain Efficiency + Auxiliary Power
   ```
   Where:
   - `P_drag = 0.5 × ρ × Cd × A × v³` (aerodynamic drag)
   - `P_rolling = Crr × m × g × v` (rolling resistance)
   - `P_slope = m × g × v × sin(slope)` (gravitational effects)

3. **Battery Energy Change** (Wh/step)
   ```
   ΔE = (P_solar - P_consumption) × Δt / 3600 × Battery Efficiency
   ```

4. **Distance** (m)
   ```
   Δd = v × Δt
   ```

The simulation stops when:
- Battery reaches the discharge limit, OR
- Maximum simulation time is reached

---

## Troubleshooting

### Server Won't Start
- **Port already in use:** Edit `server.py` and change the port number
- **Import errors:** Ensure all dependencies are installed: `pip install flask flask-cors matplotlib`

### Simulation Doesn't Run
- **Check configuration:** Run `curl http://localhost:5000/config` to verify settings
- **Invalid parameters:** Check the parameter ranges in the Configuration Parameters section

### Getting Too Much Data
- Use the default `/simulate` endpoint (without `include_details=true`) to get just the summary
- This keeps responses smaller and faster

### Plot Display Issues
- Ensure matplotlib is installed: `pip install matplotlib`
- Use `python main.py --plot` for CLI plotting

---

## Advanced Usage

### Creating a Web Interface

You can build a web frontend by:
1. Creating HTML/CSS/JavaScript files
2. Making HTTP requests to the API endpoints
3. Displaying results in charts and tables

### Batch Simulations

For running multiple simulations:

```bash
for speed in 60 80 100 120; do
  curl -X POST http://localhost:5000/simulate \
    -H "Content-Type: application/json" \
    -d "{\"target_speed_kmh\": $speed}" > result_${speed}kmh.json
done
```

### Exporting Results

The API returns JSON, which can be easily exported to:
- CSV files (for Excel)
- Databases
- Visualization tools
- Report generators

---

## Project Structure

```
solar_model/
├── api/                 # REST API implementation
│   ├── __init__.py     # Flask app factory
│   ├── routes.py       # API endpoints
│   └── validation.py   # Input validation
├── config/             # Configuration management
│   ├── __init__.py     # ConfigManager
│   ├── default.py      # Default settings
│   ├── validation.py   # Parameter validation
│   └── profiles/       # Configuration profiles
├── core/               # Core simulation engine
│   ├── __init__.py
│   ├── simulation.py   # Main simulator
│   ├── energy_balance.py # Physics calculations
│   └── results.py      # Results handling
├── main.py            # CLI entry point
├── server.py          # API server entry point
└── USAGE.md          # This file
```

---

## Support

For issues, questions, or improvements, please refer to the project documentation or contact the development team.

Happy simulating! 🚗☀️
