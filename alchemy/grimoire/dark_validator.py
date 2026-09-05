from .dark_spellbook import dark_spell_allowed_ingredients as d_allowed


def validate_dark_ingredients(ingredients: str) -> str:
    valid: bool = any(material in ingredients.lower()
                      for material in d_allowed())
    return "VALID" if valid else "INVALID"
