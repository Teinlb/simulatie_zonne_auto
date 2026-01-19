import { Play, Save, Loader } from "lucide-react";

/**
 * Action button bar with Run Simulation and Save Config buttons.
 */
export const ActionBar = ({
  isRunning,
  onRun,
  onSave,
  isLoading,
}) => {
  return (
    <div className="flex items-center justify-between bg-white rounded-xl shadow-md p-6">
      <div className="flex items-center gap-3 text-sm text-gray-600">
        {isLoading ? (
          <>
            <Loader className="w-5 h-5 animate-spin" />
            <span>Loading configuration…</span>
          </>
        ) : (
          <>
            <span>Ready to simulate</span>
          </>
        )}
      </div>

      <div className="flex items-center gap-3">
        <button
          onClick={onSave}
          disabled={isRunning || isLoading}
          className="flex items-center gap-2 bg-gray-100 text-gray-800 px-4 py-2 rounded-lg font-medium hover:bg-gray-200 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
          title="Save configuration to server"
        >
          <Save className="w-5 h-5" />
          Save Config
        </button>

        <button
          onClick={onRun}
          disabled={isRunning || isLoading}
          className="flex items-center gap-2 bg-indigo-600 text-white px-6 py-2 rounded-lg font-medium shadow-lg hover:bg-indigo-700 active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
          title="Run the simulation with current parameters"
        >
          <Play className="w-5 h-5" />
          {isRunning ? "Running..." : "Run Simulation"}
        </button>
      </div>
    </div>
  );
};
