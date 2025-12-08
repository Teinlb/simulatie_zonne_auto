/**
 * Variable metadata with descriptions and energy components.
 * Used for UI tooltips and field validation.
 */
export const VARIABLE_INFO = {
  // Drive Cycle
  drivecycle_id: {
    description: "Select driving cycle type: constant velocity or preset cycles",
    components: ["Speed profile"],
  },
  drivecycle_speed_m_s: {
    description: "Constant velocity for the drive cycle",
    components: ["Speed profile"],
  },

  // Vehicle
  vehicle_mass_kg: {
    description: "Total vehicle mass including passengers and cargo",
    components: ["Kinetic energy", "Resistance forces"],
  },
  drag_coefficient: {
    description: "Aerodynamic drag coefficient affecting air resistance",
    components: ["Aerodynamic drag"],
  },
  rolling_resistance: {
    description: "Rolling resistance coefficient from tire-road interaction",
    components: ["Rolling resistance"],
  },
  battery_capacity_wh: {
    description: "Total energy storage capacity of the battery",
    components: ["Energy storage"],
  },
  panel_area_m2: {
    description: "Total photovoltaic panel area",
    components: ["Solar energy generation"],
  },
  panel_efficiency: {
    description: "Solar panel conversion efficiency",
    components: ["Solar energy generation"],
  },

  // Environment
  ambient_temperature_c: {
    description: "Ambient air temperature affecting efficiency and performance",
    components: ["Battery efficiency", "Solar output", "Aerodynamic drag"],
  },
  solar_irradiance_w_m2: {
    description: "Solar radiation intensity hitting the vehicle",
    components: ["Solar energy generation"],
  },
  slope_deg: {
    description: "Road gradient/incline angle",
    components: ["Potential energy", "Resistance forces"],
  },
  wind_speed_ms: {
    description: "Wind speed relative to ground",
    components: ["Aerodynamic drag"],
  },

  // Simulation
  time_step_s: {
    description: "Simulation time step interval for calculations",
    components: ["Numerical accuracy"],
  },
  max_simulation_time_h: {
    description: "Maximum simulation duration",
    components: ["Computation time"],
  },
  target_speed_kmh: {
    description: "Target speed for the vehicle",
    components: ["Drive cycle"],
  },
};

/**
 * Form sections structure with field definitions.
 */
export const SECTIONS_DATA = {
  drive_cycle: [
    { name: "drive_cycle", label: "Drive Cycle", unit: "", type: "d", options: ["cruising_speed", "wltp_cycle", "upload"] },
  ],
  vehicle: [
    { name: "mass", label: "Mass", unit: "kg", type: "o" },
    { name: "cd", label: "Drag Coefficient (Cd)", unit: "-", type: "o" },
    { name: "cr", label: "Rolling Resistance (Cr)", unit: "-", type: "o" },
    { name: "length", label: "Length", unit: "m", type: "s", min: 2, max: 4 },
    { name: "width", label: "Width", unit: "m", type: "s", min: 1.5, max: 2.5 },
    { name: "height", label: "Height", unit: "m", type: "s", min: 0.4, max: 1 },
    { name: "vormingsfactor", label: "Forming Factor", unit: "-", type: "s", min: 1.5, max: 3.5 },
    { name: "battery_capacity", label: "Battery Capacity", unit: "Wh", type: "o" },
    { name: "battery_use", label: "Battery Limit", unit: "-", type: "s", min: 0, max: 0.1 },
    { name: "battery_eff", label: "Battery Efficiency", unit: "-", type: "s", min: 0.8, max: 0.98 },
    { name: "panel_area", label: "Panel Area", unit: "m²", type: "o" },
    { name: "panel_eff", label: "Panel Efficiency", unit: "-", type: "s", min: 0.12, max: 0.25 },
    { name: "drivetrain_eff", label: "Drivetrain Efficiency", unit: "-", type: "s", min: 0.8, max: 0.95 },
    { name: "auxiliary_pow", label: "Auxiliary Power", unit: "W", type: "o" },
    { name: "regenerative_eff", label: "Regenerative Efficiency", unit: "-", type: "s", min: 0.6, max: 0.9 },
  ],
  environment: [
    { name: "temperature", label: "Temperature", unit: "°C", type: "s", min: -20, max: 50 },
    { name: "solar_irradiance", label: "Solar Irradiance", unit: "W/m²", type: "s", min: 0, max: 1200 },
    { name: "slope", label: "Road Slope", unit: "°", type: "s", min: -10, max: 20 },
    { name: "air_density", label: "Air Density", unit: "kg/m³", type: "s", min: 1.0, max: 1.5 },
    { name: "wind_speed", label: "Wind Speed", unit: "m/s", type: "s", min: 0, max: 30 },
    { name: "wind_direction", label: "Wind Direction", unit: "°", type: "o" },
  ],
  simulation: [
    { name: "time_step", label: "Time Step", unit: "s", type: "s", min: 0.01, max: 1 },
    { name: "max_sim_time", label: "Max Simulation Time", unit: "h", type: "o" },
  ],
};
