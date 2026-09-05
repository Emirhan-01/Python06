from alchemy.potions import strenght_potion
from elements import create_fire
from ..elements import create_air


def lead_to_gold() -> str:
    a: str = create_air()
    s: str = strenght_potion()
    f: str = create_fire()
    return (f"Recipe transmuting Lead to Gold:"
            f" brew ’{a}’ and ’{s}’ mixed with ’{f}’")
