/**
 * Utility function to map frontend param names to backend API keys.
 * Ensures consistent translation between UI form and API payload.
 */
export const mapParamsForAPI = (p = {}) => {
  const out = {};

  if (p.vehicle_mass_kg) out.vehicle_mass_kg = Number(p.vehicle_mass_kg);
  if (p.vehicle_mass_kg == null && p.mass) out.vehicle_mass_kg = Number(p.mass);

  if (p.drag_coefficient) out.drag_coefficient = Number(p.drag_coefficient);
  if (p.drag_coefficient == null && p.cd) out.drag_coefficient = Number(p.cd);

  if (p.rolling_resistance) out.rolling_resistance = Number(p.rolling_resistance);
  if (p.rolling_resistance == null && p.cr) out.rolling_resistance = Number(p.cr);

  if (p.battery_capacity_wh) out.battery_capacity_wh = Number(p.battery_capacity_wh);
  if (p.battery_capacity_wh == null && p.battery_capacity) out.battery_capacity_wh = Number(p.battery_capacity);

  if (p.panel_area_m2) out.panel_area_m2 = Number(p.panel_area_m2);
  if (p.panel_area_m2 == null && p.panel_area) out.panel_area_m2 = Number(p.panel_area);

  if (p.panel_efficiency) out.panel_efficiency = Number(p.panel_efficiency);
  if (p.panel_efficiency == null && p.panel_eff) out.panel_efficiency = Number(p.panel_eff);

  if (p.ambient_temperature_c) out.ambient_temperature_c = Number(p.ambient_temperature_c);
  if (p.ambient_temperature_c == null && p.temperature) out.ambient_temperature_c = Number(p.temperature);

  if (p.solar_irradiance_w_m2) out.solar_irradiance_w_m2 = Number(p.solar_irradiance_w_m2);
  if (p.solar_irradiance_w_m2 == null && p.solar_irradiance) out.solar_irradiance_w_m2 = Number(p.solar_irradiance);

  if (p.slope_deg) out.slope_deg = Number(p.slope_deg);
  if (p.slope_deg == null && p.slope) out.slope_deg = Number(p.slope);

  if (p.wind_speed_ms) out.wind_speed_ms = Number(p.wind_speed_ms);
  if (p.wind_speed_ms == null && p.wind_speed) out.wind_speed_ms = Number(p.wind_speed);

  if (p.time_step_s) out.time_step_s = Number(p.time_step_s);
  if (p.time_step_s == null && p.time_step) out.time_step_s = Number(p.time_step);

  if (p.target_speed_kmh) out.target_speed_kmh = Number(p.target_speed_kmh);
  if (p.target_speed_kmh == null && p.constant_velocity) {
    // convert m/s to km/h if value looks like m/s
    out.target_speed_kmh = Number(p.constant_velocity) * 3.6;
  }

  // other direct pass-through
  if (p.initial_charge_pct) out.initial_charge_pct = Number(p.initial_charge_pct);

  return out;
};

/**
 * Translate backend preset keys to frontend field names.
 */
export const translatePresetValuesToFrontend = (values = {}) => {
  const mapped = {};

  // Vehicle mappings
  if (values.vehicle_mass_kg != null) mapped.mass = values.vehicle_mass_kg;
  if (values.frontal_area_m2 != null) mapped.frontal_area = values.frontal_area_m2;
  if (values.drag_coefficient != null) mapped.cd = values.drag_coefficient;
  if (values.rolling_resistance != null) mapped.cr = values.rolling_resistance;
  if (values.battery_capacity_wh != null) mapped.battery_capacity = values.battery_capacity_wh;
  if (values.panel_area_m2 != null) mapped.panel_area = values.panel_area_m2;
  if (values.panel_efficiency != null) mapped.panel_eff = values.panel_efficiency;

  // Environment mappings
  if (values.ambient_temperature_c != null) mapped.temperature = values.ambient_temperature_c;
  if (values.solar_irradiance_w_m2 != null) mapped.solar_irradiance = values.solar_irradiance_w_m2;
  if (values.slope_deg != null) mapped.slope = values.slope_deg;
  if (values.wind_speed_ms != null) mapped.wind_speed = values.wind_speed_ms;

  return mapped;
};
