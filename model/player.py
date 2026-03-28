from __future__ import annotations
from character import Character
from inventory import Inventory
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from enemy import Enemy
from stats import Stats

class Player(Character):
    def __init__(self, name, health, physical_attack, magic_attack=0):
        super().__init__(name, health, physical_attack, magic_attack)
        self.inventory = Inventory()
        self.ability = None 

    def set_ability(self, name: str, effect_type: str, reload_time: int, effect_value: int, duration: int = 0, target: str = None):
        """Sets the player's special ability with its properties."""
        self.ability = {
            "name": name,
            "effect_type": effect_type, #"damage", "heal", "buff", "debuff"
            "reload_time": reload_time,
            "target": target, #da definire in base al tipo di abilità
            "current_cooldown": 0,
            "effect_value": effect_value,
            "duration": duration, #solo per buff/debuff
        }

    def can_use_ability(self) -> bool:
        """Checks if the player's ability is off cooldown and can be used."""
        if self.ability is None:
            return False
        return self.ability["current_cooldown"] == 0


    def use_ability(self, target: Enemy = None):
        """Uses the player's ability on the specified target if it's off cooldown."""
        if not self.can_use_ability():
            raise Exception("Ability is on cooldown")
        
        effect_type = self.ability["effect_type"]
        effect_value = self.ability["effect_value"]

        if effect_type == "damage":
            if target is None:
                raise ValueError("Target is required for damage abilities")
            target.take_damage(effect_value)
        
        elif effect_type == "heal":
            self.heal(effect_value)
        
        elif effect_type == "buff":
            stat_to_buff = self.ability["target"]
            self.stats.apply_modifier(stat_to_buff, effect_value, self.ability["duration"])
        
        elif effect_type == "debuff":
            if target is None:
                raise ValueError("Target is required for debuff abilities")
            stat_to_debuff = self.ability["target"]
            target.apply_modifier(stat_to_debuff, effect_value, self.ability["duration"])
        
        # Set cooldown
        self.ability["current_cooldown"] = self.ability["reload_time"]