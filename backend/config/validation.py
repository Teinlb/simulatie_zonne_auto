from typing import Dict, Any

from backend.utils.parameters import get_constraints

def validate_config(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Valideert een dictionary met parameters tegen de regels in parameters.json.
    
    Args:
        input_data: Een dictionary met {parameter_naam: waarde}. 
                    Mag een gedeeltelijke set zijn (bv. alleen updates).
    
    Returns:
        De input_data als alles valide is.
        
    Raises:
        ValueError: Als een waarde buiten de min/max valt.
        TypeError: Als het datatype niet klopt (bv. tekst ipv getal).
        KeyError: (Optioneel) Als een parameter niet bestaat in de json.
    """
    
    # 1. Haal de regels op uit de JSON
    all_constraints = get_constraints()

    for key, value in input_data.items():
        
        # Stap A: Check of de parameter überhaupt bestaat in onze definitie
        if key not in all_constraints:
            # Keuze: Negeren we onbekende parameters of geven we een fout?
            # Voor veiligheid is een waarschuwing of fout vaak beter.
            print(f"Waarschuwing: Onbekende parameter '{key}' genegeerd.")
            continue

        rules = all_constraints[key]
        
        # Stap B: Type validatie
        # In JSON is 'float' vaak gewoon 'number'. In Python accepteren we int & float.
        if rules.get('type') == 'float':
            if not isinstance(value, (int, float)):
                raise TypeError(f"Fout bij '{key}': Verwachtte een getal, kreeg {type(value).__name__}.")

        # Stap C: Min/Max validatie
        # We gebruiken .get() voor het geval een parameter geen min of max heeft
        min_val = rules.get('min')
        max_val = rules.get('max')

        if min_val is not None and value < min_val:
            raise ValueError(f"Fout bij '{key}': Waarde {value} is lager dan het minimum ({min_val}).")

        if max_val is not None and value > max_val:
            raise ValueError(f"Fout bij '{key}': Waarde {value} is hoger dan het maximum ({max_val}).")

    # Als de loop finisht zonder errors:
    return input_data