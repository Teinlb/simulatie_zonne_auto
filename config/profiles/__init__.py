"""Configuration profiles for different simulation scenarios."""
from typing import Dict, Any

TESLA_MODEL3_CONFIG: Dict[str, Any] = {
    "vehicle_mass_kg": 1760.0,                        # kerb weight (EVKX) :contentReference[oaicite:0]{index=0}  
    "frontal_area_m2": 2.22,                          # uit “scan my tesla” data :contentReference[oaicite:1]{index=1}  
    "drag_coefficient": 0.23,                         # typische waarde Tesla Model 3 :contentReference[oaicite:2]{index=2}  
    "rolling_resistance": 0.011,                       # redelijk realistische Crr voor EV-banden (uit gebruikelijke literatuur / metingen)  
    "battery_capacity_wh": 60000.0,                   # ongeveer 60 kWh :contentReference[oaicite:3]{index=3}  
    "battery_efficiency": 0.95,  
    "battery_discharge_limit_pct": 0.05,  
    "initial_charge_pct": 100.0,  
    "panel_area_m2": 0.0,                              # geen panelen  
    "panel_efficiency": 0.0,  
    "panel_temperature_coefficient": 0.0,  
    "target_speed_kmh": 72.0,  
    "auxiliary_power_w": 100.0,                        # schatting voor hulpmotoren / verbruikers  
    "drivetrain_efficiency": 0.90,  
    "regenerative_braking_efficiency": 0.7,  
    "enable_thermal_model": False,  
    "enable_wind_effects": False,  
}

NISSAN_LEAF_CONFIG: Dict[str, Any] = {
    "vehicle_mass_kg": 1618.0,                         # curb weight (2021 Leaf SV) :contentReference[oaicite:6]{index=6}  
    "frontal_area_m2": 2.276,                          # uit GT-model in literatuur :contentReference[oaicite:7]{index=7}  
    "drag_coefficient": 0.28,                          # opgegeven door Nissan voor Leaf :contentReference[oaicite:8]{index=8}  
    "rolling_resistance": 0.013,                        # waardes uit literatuur voor Leaf-modellen :contentReference[oaicite:9]{index=9}  
    "battery_capacity_wh": 40000.0,                    # 40 kWh-versie :contentReference[oaicite:10]{index=10}  
    "battery_efficiency": 0.95,  
    "battery_discharge_limit_pct": 0.05,  
    "initial_charge_pct": 100.0,  
    "panel_area_m2": 0.0,                               # geen zonnepanelen  
    "panel_efficiency": 0.0,  
    "panel_temperature_coefficient": 0.0,  
    "target_speed_kmh": 72.0,  
    "auxiliary_power_w": 100.0,  
    "drivetrain_efficiency": 0.90,  
    "regenerative_braking_efficiency": 0.7,  
    "enable_thermal_model": False,  
    "enable_wind_effects": False,  
}


LIGHTYEAR_0_CONFIG: Dict[str, Any] = {
    "vehicle_mass_kg": 1575.0,                 # bron: productiegegevens
    "frontal_area_m2": 2.0,                    # geschat/consistent met familie-sedans of opgegeven WLTP-schattingen
    "drag_coefficient": 0.175,                 # Lightyear claim / designwaarde
    "rolling_resistance": 0.008,               # realistische waarde voor lage-weerstands banden
    "battery_capacity_wh": 60000.0,            # 60 kWh (totale pack capacity)
    "battery_efficiency": 0.95,
    "battery_discharge_limit_pct": 0.05,
    "initial_charge_pct": 100.0,
    "panel_area_m2": 5.0,                      # ~5 m² zonnecellen op bonnet/kap/achter
    "panel_efficiency": 0.22,                  # conservatieve aanname (~22%)
    "panel_temperature_coefficient": -0.004,
    "target_speed_kmh": 72.0,
    "auxiliary_power_w": 150.0,                # iets hoger voor comfort/elektronica in een consumentenauto
    "drivetrain_efficiency": 0.90,
    "regenerative_braking_efficiency": 0.7,
    "enable_thermal_model": False,
    "enable_wind_effects": False,
}

STELLA_VIE_CONFIG: Dict[str, Any] = {
    "vehicle_mass_kg": 375.0,                  # team-spec
    "frontal_area_m2": 1.7,                    # berekend uit width×height met vormfactor (laag profiel)
    "drag_coefficient": 0.11,                  # zeer laag door teardrop-vorm (teamwaarde/est.)
    "rolling_resistance": 0.004,               # smalle band / lage rolweerstand
    "battery_capacity_wh": 15000.0,            # 15 kWh (teamrapporten)
    "battery_efficiency": 0.95,
    "battery_discharge_limit_pct": 0.05,
    "initial_charge_pct": 100.0,
    "panel_area_m2": 5.0,                      # ca. 5.0 m² (Stella Vie); eerdere Stella-varianten ~5.8 m²
    "panel_efficiency": 0.243,                 # gebruikte SunPower-cellen ~24.3% (teamdata)
    "panel_temperature_coefficient": -0.004,
    "target_speed_kmh": 70.0,                  # praktisch stads/voorstadssnelheid (teamclaims)
    "auxiliary_power_w": 100.0,
    "drivetrain_efficiency": 0.95,
    "regenerative_braking_efficiency": 0.7,
    "enable_thermal_model": False,
    "enable_wind_effects": False,
}

NUNA_RACE_CONFIG = {
    "vehicle_mass_kg": 160.0,                  # typische orde van grootte (zeer licht)
    "frontal_area_m2": 0.6,                    # zeer smal / laag race-profiel
    "drag_coefficient": 0.10,                  # extreem laag voor solar racers
    "rolling_resistance": 0.002,               # gespecialiseerde lage-weerstand banden
    "battery_capacity_wh": 5000.0,             # ~5 kWh (racepacks zijn klein)
    "battery_efficiency": 0.95,
    "battery_discharge_limit_pct": 0.05,
    "initial_charge_pct": 100.0,
    "panel_area_m2": 6.0,                      # veel raceauto's gebruiken ~4–6 m²; oudere Nuna’s ~6 m²
    "panel_efficiency": 0.28,                  # sommige teams gebruiken Gallium-Arsenide / hoge eff. cellen (~25–30%)
    "panel_temperature_coefficient": -0.004,
    "target_speed_kmh": 60.0,                  # wedstrijd-cruise (kan variëren)
    "auxiliary_power_w": 50.0,
    "drivetrain_efficiency": 0.97,
    "regenerative_braking_efficiency": 0.8,
    "enable_thermal_model": False,
    "enable_wind_effects": False,
}



AVAILABLE_PROFILES = {
    "tesla_model_3": TESLA_MODEL3_CONFIG,
    "nissan_leaf": NISSAN_LEAF_CONFIG,
    "lightyear_0": LIGHTYEAR_0_CONFIG,
    "stella_vie": STELLA_VIE_CONFIG,
    "nuna_race": NUNA_RACE_CONFIG,
}