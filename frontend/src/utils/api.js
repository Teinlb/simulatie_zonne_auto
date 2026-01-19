const API_BASE_URL = "http://localhost:5000";

/**
 * Fetch presets and default configuration from backend.
 */
export const fetchPresetsAndDefaults = async () => {
  const res = await fetch(`${API_BASE_URL}/config`);
  if (!res.ok) throw new Error(`Failed to load presets: ${res.status}`);
  return res.json();
};

/**
 * Save/update configuration to backend.
 */
export const updateConfigOnServer = async (payload) => {
  const res = await fetch(`${API_BASE_URL}/update`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const txt = await res.text();
    throw new Error(`Save failed: ${res.status} ${txt}`);
  }
  return res.json();
};

/**
 * Run simulation with provided parameters.
 */
export const runSimulation = async (payload) => {
  const res = await fetch(`${API_BASE_URL}/simulate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const txt = await res.text();
    throw new Error(`Simulation failed: ${res.status} ${txt}`);
  }
  return res.json();
};
