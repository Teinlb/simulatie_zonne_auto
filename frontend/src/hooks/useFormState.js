import { useState } from "react";

/**
 * Custom hook to manage form state, UI toggles, and validation errors.
 */
export const useFormState = () => {
  const [errors, setErrors] = useState({});
  const [expandedInfo, setExpandedInfo] = useState({});

  const toggleInfo = (fieldName) => {
    setExpandedInfo(prev => ({
      ...prev,
      [fieldName]: !prev[fieldName],
    }));
  };

  const clearError = (field) => {
    setErrors(prev => {
      const updated = { ...prev };
      delete updated[field];
      return updated;
    });
  };

  const setError = (field, message) => {
    setErrors(prev => ({ ...prev, [field]: message }));
  };

  return {
    errors,
    setErrors,
    expandedInfo,
    toggleInfo,
    clearError,
    setError,
  };
};
