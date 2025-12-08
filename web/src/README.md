# Solar Vehicle Simulator - Frontend Architecture

## 📁 Project Structure

```
src/
├── components/          # Reusable UI components
│   ├── ActionBar.jsx           # Run & Save buttons
│   ├── LoadingOverlay.jsx       # Loading indicator
│   ├── ResultsPanel.jsx         # Simulation results display
│   ├── SectionWithPreset.jsx    # Form section with preset buttons
│   ├── SimulationForm.jsx       # Main form container
│   ├── VariableInput.jsx        # Individual input field
│   └── index.js                 # Component exports
│
├── hooks/              # Custom React hooks
│   ├── useFormState.js          # Form errors & UI state
│   ├── usePresetsAndDefaults.js # Presets & initial params
│   ├── useSimulation.js         # Simulation execution
│   └── index.js                 # Hook exports
│
├── utils/              # Utility functions
│   ├── api.js                   # API calls (fetch wrappers)
│   ├── paramMapper.js           # Field name translations
│   ├── validators.js            # Form validation
│   └── index.js                 # Utility exports
│
├── constants/          # Constants & configuration
│   └── variableInfo.js          # Variable metadata & form schema
│
├── SimulationFrontend.jsx  # Main component (orchestrator)
├── App.jsx                 # App wrapper
└── main.jsx                # Entry point
```

## 🏗️ Architecture

### Components
- **Presentational**: `VariableInput`, `ActionBar`, `LoadingOverlay`, `ResultsPanel`
- **Container**: `SimulationForm`, `SectionWithPreset`
- **Orchestrator**: `SimulationFrontend`

### Hooks
- **`usePresetsAndDefaults`**: Loads presets from API, initializes params
- **`useFormState`**: Manages validation errors and UI toggles
- **`useSimulation`**: Handles API calls for simulation & config save

### Utils
- **`api.js`**: Abstracts HTTP calls (`fetch`)
- **`paramMapper.js`**: Translates frontend field names ↔ backend API keys
- **`validators.js`**: Validation logic for form fields

### Constants
- **`variableInfo.js`**: Variable metadata (descriptions, units) & form schema

## 🔄 Data Flow

```
SimulationFrontend (Main)
    ├─ usePresetsAndDefaults() → Load presets, init params
    ├─ useFormState() → Manage errors, toggles
    ├─ useSimulation() → Run simulation, save config
    │
    └─ SimulationForm (child)
        ├─ SectionWithPreset (per category)
        │   └─ VariableInput (per field)
        │
        └─ ActionBar (Run & Save buttons)
        └─ ResultsPanel (Show results)
```

## 🚀 Usage

### Start Frontend
```bash
cd web
npm install
npm run dev
```

### Add New Component
1. Create file in `components/`
2. Export in `components/index.js`
3. Import in parent as: `import { NewComponent } from "./components"`

### Add New Field
1. Add to `SECTIONS_DATA` in `constants/variableInfo.js`
2. Add to `VARIABLE_INFO` if tooltip needed
3. Add mapping in `utils/paramMapper.js` if field name differs from backend

### Add New API Endpoint
1. Create function in `utils/api.js`
2. Call from hook (e.g., `useSimulation.js`)
3. Handle errors appropriately

## 🎨 Styling

All components use **Tailwind CSS**. Classes are inline for easy customization.

## ✅ Benefits of This Structure

- ✨ **Separation of Concerns**: Logic, UI, and utilities are separated
- 📦 **Reusability**: Components and hooks can be reused across the app
- 🧪 **Testability**: Each piece can be tested independently
- 🔧 **Maintainability**: Easy to find and update code
- 📈 **Scalability**: Easy to add new features without touching core files
