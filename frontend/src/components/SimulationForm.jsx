import { useMemo } from "react";
import { SECTIONS_DATA } from "../constants/variableInfo";
import { SectionWithPreset } from "./SectionWithPreset";

/**
 * Main form component that renders all simulation parameter sections.
 */
export const SimulationForm = ({
  params,
  handleChange,
  expandedInfo,
  toggleInfo,
  errors,
  presets,
  onPresetSelect,
  handleFileChange,
}) => {
  const sectionsData = useMemo(() => SECTIONS_DATA, []);

  return (
    <div className="space-y-6">
      {/* Drive Cycle Section */}
      <SectionWithPreset
        title="Drive Cycle"
        description="Configure your driving cycle parameters"
        variables={sectionsData.drive_cycle}
        params={params}
        handleChange={handleChange}
        expandedInfo={expandedInfo}
        toggleInfo={toggleInfo}
        errors={errors}
        presets={presets?.drivecycle}
        onPresetSelect={(key) => onPresetSelect("drivecycle", key)}
        handleFileChange={handleFileChange}
      />

      {/* Vehicle Section */}
      <SectionWithPreset
        title="Vehicle"
        description="Vehicle specifications and components"
        variables={sectionsData.vehicle}
        params={params}
        handleChange={handleChange}
        expandedInfo={expandedInfo}
        toggleInfo={toggleInfo}
        errors={errors}
        presets={presets?.vehicle}
        onPresetSelect={(key) => onPresetSelect("vehicle", key)}
      />

      {/* Environment Section */}
      <SectionWithPreset
        title="Environment"
        description="Environmental conditions and weather"
        variables={sectionsData.environment}
        params={params}
        handleChange={handleChange}
        expandedInfo={expandedInfo}
        toggleInfo={toggleInfo}
        errors={errors}
        presets={presets?.environment}
        onPresetSelect={(key) => onPresetSelect("environment", key)}
      />

      {/* Simulation Section */}
      <SectionWithPreset
        title="Simulation"
        description="Simulation settings and parameters"
        variables={sectionsData.simulation}
        params={params}
        handleChange={handleChange}
        expandedInfo={expandedInfo}
        toggleInfo={toggleInfo}
        errors={errors}
      />
    </div>
  );
};
