from item import Item
from character import Character
from random import randint

class Weapon(Item):
    def __init__(self, name, item_type, rarity, min_damage, max_damage, weapon_type, weapon_attribute):
        super().__init__(name, item_type, rarity, magical_property=None)
        if not isinstance(min_damage, int) or not isinstance(max_damage, int):
            raise TypeError("min_damage and max_damage must be integers")
        if min_damage < 0 or max_damage < 0:
            raise ValueError("min_damage and max_damage must be non-negative")
        if min_damage > max_damage:
            raise ValueError("min_damage cannot be greater than max_damage")
        if weapon_type not in ['melee', 'ranged', 'magic']:
            raise ValueError("weapon_type must be one of: 'melee', 'ranged', 'magic'")
        if weapon_attribute not in ['strength', 'dexterity', 'intelligence']:
            raise ValueError("weapon_attribute must be one of: 'strength', 'dexterity', 'intelligence'")

        self.min_damage = min_damage
        self.max_damage = max_damage
        self.weapon_type = weapon_type
        self.weapon_attribute = weapon_attribute
        self.magical_property = self.magical_property
    
    def get_damage(self, wielder: 'Character') -> tuple[int, str]:
        """Calculates the damage dealt by the weapon based on its damage range and the wielder's attributes."""
        damage = randint(self.min_damage, self.max_damage) 
        damage += wielder.stats.get_modifier(wielder.stats.base_stats[self.weapon_attribute])
        if self.weapon_attribute in ['strength', 'dexterity']:
            damage_type = "physical"
        elif self.weapon_attribute == 'intelligence':
            damage_type = "magic"
        return damage, damage_type