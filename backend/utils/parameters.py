import json
from pathlib import Path
from typing import Dict, Any

def _load_parameter_file() -> Dict[str, Any]:
    """
    Interne hulpfunctie om het JSON bestand te vinden en te laden.
    Berekent het pad relatief aan dit python bestand.
    """
    current_script_path = Path(__file__).resolve()
    
    root_dir = current_script_path.parent.parent.parent
    
    json_path = root_dir / 'config_data' / 'parameters.json'
    
    if not json_path.exists():
        raise FileNotFoundError(f"Configuratiebestand niet gevonden op: {json_path}")

    with open(json_path, 'r') as f:
        return json.load(f)

def get_defaults() -> Dict[str, Any]:
    """
    Laadt parameters.json en retourneert alleen de default waarden.
    """
    data = _load_parameter_file()
    return {key: val['default'] for key, val in data.items()}

def get_constraints() -> Dict[str, Any]:
    """
    Laadt parameters.json en retourneert alleen de constraints.
    """
    data = _load_parameter_file()
    return {key: val['constraints'] for key, val in data.items()}