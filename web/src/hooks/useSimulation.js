import { useState } from "react";
import { runSimulation, updateConfigOnServer } from "../utils/api";
import { mapParamsForAPI } from "../utils/paramMapper";

/**
 * Custom hook to manage simulation actions (run, save).
 */
export const useSimulation = () => {
  const [isRunning, setIsRunning] = useState(false);
  const [simulationResults, setSimulationResults] = useState(null);
  const [simulationError, setSimulationError] = useState(null);

  const handleRunSimulation = async (params, validate) => {
    if (!validate(params)) return null;

    setIsRunning(true);
    setSimulationResults(null);
    setSimulationError(null);

    try {
      const payload = mapParamsForAPI(params || {});
      const data = await runSimulation(payload);
      setSimulationResults(data);
      return data;
    } catch (err) {
      console.error(err);
      setSimulationError(err.message);
      throw err;
    } finally {
      setIsRunning(false);
    }
  };

  const handleSaveConfig = async (params, validate) => {
    if (!validate(params)) return null;

    try {
      const payload = mapParamsForAPI(params || {});
      const data = await updateConfigOnServer(payload);
      return data;
    } catch (err) {
      console.error(err);
      setSimulationError(err.message);
      throw err;
    }
  };

  return {
    isRunning,
    simulationResults,
    simulationError,
    handleRunSimulation,
    handleSaveConfig,
  };
};
