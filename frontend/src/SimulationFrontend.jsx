/**
 * Main refactored simulation frontend component.
 * Orchestrates presets, parameters, validation, and simulation execution.
 */

import {
  LoadingOverlay,
  SimulationForm,
  ActionBar,
  ResultsPanel,
} from "./components";
import {
  usePresetsAndDefaults,
  useFormState,
  useSimulation,
} from "./hooks";
import { validateParams } from "./utils/validators";
import { translatePresetValuesToFrontend } from "./utils/paramMapper";

export default function SimulationFrontend() {
  // Load presets and initialize params
  const { presets, params, setParams, isLoading, error: presetsError } = usePresetsAndDefaults();

  // Manage form state (errors, info toggles)
  const { errors, setErrors, expandedInfo, toggleInfo, clearError } = useFormState();

  // Manage simulation (run, save, results)
  const {
    isRunning,
    simulationResults,
    simulationError,
    handleRunSimulation,
    handleSaveConfig,
  } = useSimulation();

  // Handle parameter changes
  const handleChange = (field, value) => {
    setParams(prev => ({ ...prev, [field]: value }));
    clearError(field);
  };

  // Handle preset selection
  const handlePresetSelect = (presetType, presetKey) => {
    if (!presets) return;
    const group = presets[presetType];
    if (!group) return;
    const preset = group[presetKey];
    if (!preset) return;

    const mapped = translatePresetValuesToFrontend(preset.values || {});
    setParams(prev => ({ ...prev, ...mapped }));
  };

  // Handle file upload
  const handleFileChange = (e) => {
    const file = e.target.files?.[0];
    if (file) handleChange("cycle_file", file);
  };

  // Run simulation
  const onRunSimulation = async () => {
    try {
      await handleRunSimulation(params, (p) => {
        const newErrors = validateParams(p);
        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
      });
    } catch (err) {
      console.error(err);
    }
  };

  // Save configuration
  const onSaveConfig = async () => {
    try {
      await handleSaveConfig(params, (p) => {
        const newErrors = validateParams(p);
        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
      });
      alert("Configuration saved successfully!");
    } catch (err) {
      console.error(err);
      alert(`Error saving configuration: ${err.message}`);
    }
  };

  // Dismiss results
  const onDismissResults = () => {
    // Results are cleared by parent state management
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 p-6 md:p-10">
      {isLoading && <LoadingOverlay />}

      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Solar Vehicle Simulator</h1>
          <p className="text-gray-600">Configure vehicle, environment, and simulation parameters</p>
        </div>

        {/* Error banner if presets failed to load */}
        {presetsError && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-800">
            <p className="font-semibold">Failed to load presets:</p>
            <p className="text-sm">{presetsError}</p>
          </div>
        )}

        {/* Simulation Form */}
        <SimulationForm
          params={params}
          handleChange={handleChange}
          expandedInfo={expandedInfo}
          toggleInfo={toggleInfo}
          errors={errors}
          presets={presets}
          onPresetSelect={handlePresetSelect}
          handleFileChange={handleFileChange}
        />

        {/* Action Bar */}
        <div className="mt-6">
          <ActionBar
            isRunning={isRunning}
            onRun={onRunSimulation}
            onSave={onSaveConfig}
            isLoading={isLoading}
          />
        </div>

        {/* Results Panel */}
        {(simulationResults || simulationError) && (
          <div className="mt-6">
            <ResultsPanel
              results={simulationResults}
              error={simulationError}
              onDismiss={onDismissResults}
            />
          </div>
        )}
      </div>
    </div>
  );
}