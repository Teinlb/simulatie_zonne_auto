import { Info, AlertCircle, Upload } from "lucide-react";
import { VARIABLE_INFO } from "../constants/variableInfo";

/**
 * Single input field component supporting text, number, range, select, and file inputs.
 */
export const VariableInput = ({
  variable,
  value,
  onChange,
  isExpanded,
  onToggleInfo,
  error,
  onFileChange,
}) => {
  const info = VARIABLE_INFO[variable.name];

  return (
    <div className="flex flex-col gap-3">
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <label className="text-sm font-semibold text-gray-900">
            {variable.label}
            {variable.unit && <span className="text-gray-500 font-normal"> ({variable.unit})</span>}
          </label>
        </div>
        {info && (
          <button
            onClick={onToggleInfo}
            className="ml-2 text-gray-400 hover:text-gray-600 transition-colors p-1"
            title="More information"
          >
            <Info className="w-4 h-4" />
          </button>
        )}
      </div>

      {/* Info Box */}
      {info && isExpanded && (
        <div className="bg-blue-50 border-l-4 border-blue-300 p-3 rounded text-sm">
          <p className="text-gray-700 mb-2">{info.description}</p>
          <div className="text-xs text-gray-600">
            <strong>Energy Components:</strong> {info.components.join(", ")}
          </div>
        </div>
      )}

      {/* Input Fields */}
      {variable.name === "cycle_file" ? (
        <label className="border border-gray-300 rounded-lg px-4 py-2.5 cursor-pointer hover:bg-gray-50 transition flex items-center gap-2 text-gray-700">
          <Upload className="w-5 h-5 text-gray-400" />
          <span className="text-sm">Choose file...</span>
          <input
            type="file"
            onChange={onFileChange}
            accept=".csv,.txt,.json"
            className="hidden"
          />
        </label>
      ) : variable.type === "s" ? (
        <div className="space-y-2">
          <input
            type="range"
            min={variable.min}
            max={variable.max}
            step={0.01}
            value={value || 0}
            onChange={(e) => onChange(e.target.value)}
            className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer accent-indigo-600"
          />
          <div className="flex justify-between items-center">
            <input
              type="number"
              value={value || ""}
              onChange={(e) => onChange(e.target.value)}
              className="w-20 border border-gray-300 rounded-lg px-3 py-1.5 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500"
            />
            <span className="text-xs text-gray-500">{variable.min} - {variable.max}</span>
          </div>
        </div>
      ) : variable.type === "d" ? (
        <select
          value={value || ""}
          onChange={(e) => onChange(e.target.value)}
          className={`border rounded-lg px-4 py-2.5 text-gray-900 focus:outline-none focus:ring-2 transition bg-white ${
            error
              ? "border-red-300 focus:ring-red-500"
              : "border-gray-300 focus:ring-indigo-500"
          }`}
        >
          <option value="">Select option</option>
          {variable.options?.map(opt => (
            <option key={opt} value={opt}>{opt.replace(/_/g, " ")}</option>
          ))}
        </select>
      ) : (
        <input
          type="number"
          value={value || ""}
          onChange={(e) => onChange(e.target.value)}
          placeholder={`Enter ${variable.label.toLowerCase()}`}
          className={`border rounded-lg px-4 py-2.5 text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 transition ${
            error
              ? "border-red-300 focus:ring-red-500"
              : "border-gray-300 focus:ring-indigo-500"
          }`}
        />
      )}

      {error && (
        <span className="text-sm text-red-600 flex items-center gap-1">
          <AlertCircle className="w-4 h-4" />
          {error}
        </span>
      )}
    </div>
  );
};
