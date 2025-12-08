import { VariableInput } from "./VariableInput";

/**
 * Section component with preset buttons and variable inputs.
 * Displays a group of related parameters with optional preset buttons.
 */
export const SectionWithPreset = ({
  title,
  description,
  variables,
  params,
  handleChange,
  expandedInfo,
  toggleInfo,
  errors,
  presets,
  onPresetSelect,
  handleFileChange,
}) => {
  return (
    <div className="bg-white rounded-xl shadow-md overflow-hidden hover:shadow-lg transition-shadow">
      <div className="p-6 border-b border-gray-200">
        <h2 className="text-2xl font-semibold text-gray-900 mb-1">{title}</h2>
        <p className="text-sm text-gray-600">{description}</p>

        {presets && Object.keys(presets).length > 0 && (
          <div className="mt-4 flex gap-2 flex-wrap">
            {Object.entries(presets).map(([key, preset]) => (
              <button
                key={key}
                onClick={() => onPresetSelect(key)}
                className="px-4 py-2 bg-indigo-50 hover:bg-indigo-100 text-indigo-700 rounded-lg text-sm font-medium transition-colors"
                title={preset.description || `Load ${key} preset`}
              >
                {preset.name || key.replace(/_/g, " ")}
              </button>
            ))}
          </div>
        )}
      </div>

      <div className="p-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {variables.map(variable => (
            <VariableInput
              key={variable.name}
              variable={variable}
              value={params[variable.name]}
              onChange={(v) => handleChange(variable.name, v)}
              isExpanded={expandedInfo[variable.name]}
              onToggleInfo={() => toggleInfo(variable.name)}
              error={errors[variable.name]}
              onFileChange={handleFileChange}
            />
          ))}
        </div>
      </div>
    </div>
  );
};
