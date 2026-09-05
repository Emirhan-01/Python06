def validate_ingredients(ingredients: str) -> str:
    from alchemy.grimoire import l_allowed
    valid: bool = any(material in ingredients.lower()
                      for material in l_allowed())
    return "VALID" if valid else "INVALID"
