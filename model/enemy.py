from __future__ import annotations
from character import Character
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from player import Player

class Enemy(Character):
    def __init__(self, name, health, physical_attack: tuple, magic_attack: tuple=0, physical_defense=0, magic_defense=0, attack_type="physical"):
        super().__init__(name, health)
        self.physical_defense = physical_defense
        self.magic_defense = magic_defense
        self.attack_type = attack_type

    def attack(self, target: Player) -> int:
        """Calculates and applies damage to a target player based on the enemy's attack type."""
        if self.attack_type == "physical":
            damage = self.stats.get_stat("strength") + self.physical_defense
            damage_type = "physical"
        elif self.attack_type == "magic":
            damage = self.stats.get_stat("intelligence") + self.magic_defense
            damage_type = "magic"
        else:
            raise ValueError("attack_type must be 'physical' or 'magic'")
        
        effective_damage = target.take_damage(damage, damage_type)
        return effective_damage


class Boss(Enemy):
    def __init__(self, name, health, physical_attack: tuple, magic_attack: tuple=0, physical_defense=0, magic_defense=0, attack_type="physical", special_ability=None):
        super().__init__(name, health, physical_attack, magic_attack, physical_defense, magic_defense, attack_type)
        self.special_ability = special_ability
    
    def can_use_ability(self) -> bool:
        """Checks if the player's ability is off cooldown and can be used."""
        if self.special_ability is None:
            return False
        return self.special_ability["current_cooldown"] == 0


    def use_ability(self, target: Enemy = None):
        """Uses the player's ability on the specified target if it's off cooldown."""
        if not self.can_use_ability():
            raise Exception("Ability is on cooldown")
        
        effect_type = self.special_ability["effect_type"]
        effect_value = self.special_ability["effect_value"]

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
            stat_to_debuff = self.special_ability["target"]
            target.apply_modifier(stat_to_debuff, effect_value, self.special_ability["duration"])
        
        # Set cooldown
        self.special_ability["current_cooldown"] = self.special_ability["reload_time"]