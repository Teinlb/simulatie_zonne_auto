import { AlertCircle, CheckCircle } from "lucide-react";

/**
 * Results panel showing simulation results or error messages.
 */
export const ResultsPanel = ({ results, error, onDismiss }) => {
  if (!results && !error) return null;

  return (
    <div className="bg-white rounded-xl shadow-md overflow-hidden border-l-4 border-indigo-600">
      <div className="p-6">
        {error ? (
          <div className="flex items-start gap-4">
            <AlertCircle className="w-6 h-6 text-red-600 flex-shrink-0 mt-0.5" />
            <div className="flex-1">
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Simulation Error</h3>
              <p className="text-sm text-gray-700 mb-4">{error}</p>
              <button
                onClick={onDismiss}
                className="px-4 py-2 bg-gray-100 hover:bg-gray-200 text-gray-800 rounded-lg text-sm font-medium transition-colors"
              >
                Dismiss
              </button>
            </div>
          </div>
        ) : (
          <div>
            <div className="flex items-center gap-2 mb-4">
              <CheckCircle className="w-6 h-6 text-green-600" />
              <h3 className="text-lg font-semibold text-gray-900">Simulation Complete</h3>
            </div>

            {results?.summary && (
              <div className="space-y-6">
                {/* Total Distance & Time */}
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-4 rounded-lg">
                    <p className="text-xs text-blue-600 font-semibold uppercase tracking-wide">Total Distance</p>
                    <p className="text-2xl font-bold text-blue-900 mt-1">
                      {results.summary.total_distance?.value || 0} {results.summary.total_distance?.unit}
                    </p>
                  </div>
                  <div className="bg-gradient-to-br from-green-50 to-green-100 p-4 rounded-lg">
                    <p className="text-xs text-green-600 font-semibold uppercase tracking-wide">Total Time</p>
                    <p className="text-2xl font-bold text-green-900 mt-1">
                      {results.summary.total_time?.value || 0} {results.summary.total_time?.unit}
                    </p>
                  </div>
                </div>

                {/* Average Speed & Battery */}
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-4 rounded-lg">
                    <p className="text-xs text-purple-600 font-semibold uppercase tracking-wide">Avg Speed</p>
                    <p className="text-2xl font-bold text-purple-900 mt-1">
                      {results.summary.average_speed?.value || 0} {results.summary.average_speed?.unit}
                    </p>
                  </div>
                  <div className="bg-gradient-to-br from-orange-50 to-orange-100 p-4 rounded-lg">
                    <p className="text-xs text-orange-600 font-semibold uppercase tracking-wide">Battery</p>
                    <p className="text-2xl font-bold text-orange-900 mt-1">
                      {results.summary.battery_status?.final}% {results.summary.battery_status?.unit}
                    </p>
                  </div>
                </div>

                {/* Power Overview */}
                {results.summary.power_overview && (
                  <div className="border-t pt-4">
                    <h4 className="text-sm font-semibold text-gray-900 mb-3">Power Overview</h4>
                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <p className="text-xs text-gray-600">Avg Consumption</p>
                        <p className="text-lg font-semibold text-gray-900">
                          {results.summary.power_overview.average_consumption?.value} {results.summary.power_overview.average_consumption?.unit}
                        </p>
                      </div>
                      <div>
                        <p className="text-xs text-gray-600">Avg Solar Input</p>
                        <p className="text-lg font-semibold text-gray-900">
                          {results.summary.power_overview.average_solar_input?.value} {results.summary.power_overview.average_solar_input?.unit}
                        </p>
                      </div>
                    </div>
                  </div>
                )}

                <button
                  onClick={onDismiss}
                  className="w-full px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg font-medium transition-colors"
                >
                  Close
                </button>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
