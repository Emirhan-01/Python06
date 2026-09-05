from alchemy.elements import create_air, create_earth
import elements


def healing_potion() -> str:
    a: str = create_air()
    e: str = create_earth()
    return f"Healing potion brewed with’{e}’ and ’{a}"


def strenght_potion() -> str:
    f: str = elements.create_fire()
    w: str = elements.create_water()
    return f"Strength potion brewed with ’{f}’ and ’{w}"
