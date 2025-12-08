import { Loader } from "lucide-react";

/**
 * Loading overlay shown while presets are loading.
 */
export const LoadingOverlay = () => {
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-white/80">
      <div className="text-center">
        <Loader className="animate-spin mx-auto w-8 h-8 text-indigo-600" />
        <div className="mt-4 text-gray-700 font-medium">Loading presets…</div>
      </div>
    </div>
  );
};
