class Item:
    def __init__(self, name, item_type, rarity, magical_property=None):
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if not isinstance(item_type, str):
            raise TypeError("item_type must be a string")
        if item_type not in ['Weapon', 'Armor', 'Consumable', 'shield', 'jewelry']:
            raise ValueError("item_type must be one of: 'Weapon', 'Armor', 'Consumable', 'shield', 'jewelry'")
        if not isinstance(rarity, str):
            raise TypeError("rarity must be a string")
        if rarity not in ['Common', 'Uncommon', 'Rare', 'Epic', 'Legendary']:
            raise ValueError("rarity must be one of: 'Common', 'Uncommon', 'Rare', 'Epic', 'Legendary'")

        self.name = name
        self.item_type = item_type
        self.rarity = rarity
        self.magical_property = magical_property