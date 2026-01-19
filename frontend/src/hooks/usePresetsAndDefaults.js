import { useState, useEffect } from "react";
import { fetchPresetsAndDefaults } from "../utils/api";
import { translatePresetValuesToFrontend } from "../utils/paramMapper";

/**
 * Custom hook to manage presets and initialization.
 * Loads presets from API, converts to maps, initializes params from defaults.
 */
export const usePresetsAndDefaults = () => {
  const [presets, setPresets] = useState(null);
  const [params, setParams] = useState({});
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let mounted = true;

    const load = async () => {
      try {
        const data = await fetchPresetsAndDefaults();

        // Convert preset arrays to maps keyed by id
        const maps = {};
        Object.entries(data.categories || {}).forEach(([cat, arr]) => {
          const m = {};
          (arr || []).forEach(item => {
            const id = item.id || item.name || JSON.stringify(item);
            m[id] = item;
          });
          maps[cat] = m;
        });

        if (!mounted) return;
        setPresets(maps);

        // Initialize params from default presets
        const defaults = data.default || {};
        const initialParams = {};

        if (defaults.vehicle && maps.vehicle?.[defaults.vehicle]) {
          const vehicleValues = maps.vehicle[defaults.vehicle].values || {};
          const translated = translatePresetValuesToFrontend(vehicleValues);
          Object.assign(initialParams, translated);
        }

        if (defaults.environment && maps.environment?.[defaults.environment]) {
          const envValues = maps.environment[defaults.environment].values || {};
          const translated = translatePresetValuesToFrontend(envValues);
          Object.assign(initialParams, translated);
        }

        if (defaults.drivecycle && maps.drivecycle?.[defaults.drivecycle]) {
          const dc = maps.drivecycle[defaults.drivecycle];
          if (dc.speed_m_s != null) initialParams.constant_velocity = dc.speed_m_s;
          if (dc.values) {
            const translated = translatePresetValuesToFrontend(dc.values);
            Object.assign(initialParams, translated);
          }
        }

        if (data.other_settings) {
          if (data.other_settings.time_step_s) initialParams.time_step_s = data.other_settings.time_step_s;
          if (data.other_settings.simulation_duration_s) initialParams.simulation_duration_s = data.other_settings.simulation_duration_s;
        }

        setParams(initialParams);
      } catch (err) {
        console.error(err);
        setError(err.message);
        setPresets({});
        setParams({});
      } finally {
        if (mounted) setIsLoading(false);
      }
    };

    load();
    return () => { mounted = false; };
  }, []);

  return { presets, params, setParams, isLoading, error };
};
