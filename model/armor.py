from item import Item

class Armor(Item):
    def __init__(self, name, item_type, rarity, physical_defense, magic_defense = 0):
        super().__init__(name, item_type, rarity, magical_property=None)
        if not isinstance(physical_defense, int):
            raise TypeError("physical_defense must be an integer")
        if physical_defense < 0:
            raise ValueError("physical_defense must be non-negative")
        if not isinstance(magic_defense, int):
            raise TypeError("magic_defense must be an integer")
        if magic_defense < 0:
            raise ValueError("magic_defense must be non-negative")

        self.physical_defense = physical_defense
        self.magic_defense = magic_defense
        self.magical_property = self.magical_property

    def get_defense(self) -> tuple[int, int]:
        """Returns the physical and magic defense values of the armor."""
        return self.physical_defense, self.magic_defense