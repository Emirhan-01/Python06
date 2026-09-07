
def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly\n")
    print("Circular import is being tested...")

    from alchemy.grimoire.dark_spellbook import dark_spell_record

    result = dark_spell_record("Fantasy", "Earth, wind and fire")
    print(f"Testing record dark spell: {result}")


main()
