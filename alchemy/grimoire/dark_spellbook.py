from .dark_validator import validate_dark_ingredients as v_d_i


def dark_spell_allowed_ingredients() -> list[str]:
    materials: list[str] = ["bats", "frogs", "arsenic", "eyeball"]
    return materials


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    result: str = v_d_i(ingredients)
    return f"Spell recorded: {spell_name} ({ingredients} - {result})"
