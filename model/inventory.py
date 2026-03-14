from item import Item

class Inventory:
    def __init__(self):
        self.slots = {
            'first_hand': None,
            'armor': None,
            'jewelry_1': None,
            'jewelry_2': None,
            }
        self.consumables = {
            'fist_slot': None,
            'second_slot': None,
            'third_slot': None,
        }

    def equip_item(self, item: Item) -> None:
        """Equip an item to a specific slot."""
        for slot in self.slots:
            if self.slots[slot] is None:
                if not isinstance(item, Item):
                    raise TypeError("item must be an instance of Item")
                if item.item_type not in ['Weapon', 'Armor', 'shield', 'jewelry']:
                    raise ValueError("item must be of type 'Weapon', 'Armor', 'shield' or 'jewelry'")
                
                self.slots[slot] = item
                return

    def add_consumable(self, item: Item) -> None:
        """Add a consumable item to a specific slot."""
        for slot in self.consumables:
            if self.consumables[slot] is None:
                if not isinstance(item, Item):
                    raise TypeError("item must be an instance of Item")
                if item.item_type != 'Consumable':
                    raise ValueError("item must be of type 'Consumable'")
                
                self.consumables[slot] = item
                return
