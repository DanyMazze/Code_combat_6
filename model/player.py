from character import Character
from inventory import Inventory
from enemy import Enemy
from stats import Stats

class Player(Character):
    def __init__(self, name, health, physical_attack, magic_attack=0):
        super().__init__(name, health, physical_attack, magic_attack)
        self.stats = Stats()
        self.inventory = Inventory()
        self.ability = None 

    def set_ability(self, name: str, effect_type: str, reload_time: int, effect_value: int):
        """Sets the player's special ability with its properties."""
        self.ability = {
            "name": name,
            "effect_type": effect_type, #"damage", "heal", "buff", "debuff"
            "reload_time": reload_time,
            "current_cooldown": 0,
            "effect_value": effect_value
        }

    def can_use_ability(self) -> bool:
        """Checks if the player's ability is off cooldown and can be used."""
        if self.ability is None:
            return False
        return self.ability["current_cooldown"] == 0


    def use_ability(self, target: Enemy = None):
        pass


