import schema from "../constants/param_schema.json";

export const validateParams = (params = {}) => {
  const errors = {};

  Object.keys(schema).forEach((canon) => {
    const meta = schema[canon];
    // check presence for required fields: use defaults to determine optionality
    const aliases = [canon].concat(meta.aliases || []);
    const foundKey = aliases.find((a) => params[a] !== undefined && params[a] !== "");
    const value = foundKey ? params[foundKey] : undefined;

    if (value === undefined || value === null || value === "") {
      // optional: only mark required for core fields (no default means required)
      if (meta.default === undefined) errors[canon] = "Required field";
      return;
    }

    if (meta.input === "number") {
      const n = Number(value);
      if (Number.isNaN(n)) {
        errors[canon] = "Must be a number";
        return;
      }
      if (meta.min !== undefined && n < meta.min) errors[canon] = `Must be >= ${meta.min}`;
      if (meta.max !== undefined && n > meta.max) errors[canon] = `Must be <= ${meta.max}`;
    }
  });

  return errors;
};

export const isValidParams = (params = {}) => Object.keys(validateParams(params)).length === 0;
