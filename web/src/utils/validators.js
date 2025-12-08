/**
 * Validation utilities for simulation parameters.
 */

export const validateParams = (params = {}) => {
  const newErrors = {};
  const requiredFields = ["mass", "cd", "cr", "battery_capacity", "panel_area", "temperature", "time_step"];

  requiredFields.forEach(field => {
    if (params[field] === "" || params[field] === null || params[field] === undefined) {
      newErrors[field] = "Required field";
    } else if (Number(params[field]) < 0) {
      newErrors[field] = "Must be non-negative";
    }
  });

  return newErrors;
};

export const isValidParams = (params = {}) => {
  const errors = validateParams(params);
  return Object.keys(errors).length === 0;
};
