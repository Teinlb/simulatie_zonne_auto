import json, urllib.request
url = "http://127.0.0.1:5000/simulate"
payload = {
  "time_step_s": 1,
  "max_simulation_time_h": 0.1,
  "battery_capacity_wh": 15000,
  "available_capacity_pct": 100,
  "vehicle_mass_kg": 375,
  "frontal_area_m2": 1.7,
  "drag_coefficient": 0.11,
  "rolling_resistance": 0.004,
  "panel_area_m2": 5.0,
  "panel_efficiency": 0.243,
  "solar_irradiance_w_m2": 1000,
  "ambient_temperature_c": 25,
  "target_speed_kmh": 50,
  "auxiliary_power_w": 200,
  "drivetrain_efficiency": 0.9,
  "battery_efficiency": 0.95,
  "acceleration_m_s2": 0.0,
  "enable_wind_effects": False,
  "enable_thermal_model": False
}
req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={"Content-Type":"application/json"})
try:
    with urllib.request.urlopen(req, timeout=10) as r:
        print(r.read().decode())
except Exception as e:
    print('REQUEST_ERROR:', e)
