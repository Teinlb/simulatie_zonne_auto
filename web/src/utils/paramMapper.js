import schema from "../constants/param_schema.json";

// Build alias -> canonical map once
const aliasToCanon = {};
Object.keys(schema).forEach((canon) => {
  const meta = schema[canon];
  aliasToCanon[canon] = canon;
  (meta.aliases || []).forEach((a) => (aliasToCanon[a] = canon));
});

export const mapParamsForAPI = (p = {}) => {
  const out = {};

  Object.entries(p).forEach(([k, v]) => {
    const canon = aliasToCanon[k] || k;
    if (v == null || v === "") return; // skip empty

    const meta = schema[canon] || {};
    if (meta.input === "checkbox") {
      out[canon] = Boolean(v);
      return;
    }

    if (canon === "target_speed_kmh" && k === "constant_velocity") {
      // frontend may provide m/s — convert to km/h
      out[canon] = Number(v) * 3.6;
      return;
    }

    // numeric coercion where appropriate
    if (meta.input === "number" || typeof v === "number") {
      out[canon] = Number(v);
    } else {
      out[canon] = v;
    }
  });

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
