def light_spell_allowed_ingredients() -> list[str]:
    materials: list[str] = ["earth", "air", "fire", "water"]
    return materials


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients as v_i
    result: str = v_i(ingredients)
    return f"Spell recorded: {spell_name} ({ingredients} - {result})"
