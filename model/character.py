import typing

class Character:
    def __init__(self, name, health, physical_attack, magic_attack=0):
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("health must be a positive integer")
        if not isinstance(physical_attack, int) or physical_attack < 0:
            raise ValueError("physical_attack must be a non-negative integer")
        if not isinstance(magic_attack, int) or magic_attack < 0:
            raise ValueError("magic_attack must be a non-negative integer")
        self.name = name
        self.max_health = health
        self.health = self.max_health
        self.physical_attack = physical_attack
        self.magic_attack = magic_attack
        self.physical_defense = 0
        self.magic_defense = 0

    def take_damage(self, damage: int, damage_type: str = "physical") -> int:
        """Reduces the character's health by the specified damage amount, ensuring that health does not drop below zero."""
        if damage_type == "physical":
            effective_damage = max(0, damage - self.physical_defense)
        elif damage_type == "magic":
            effective_damage = max(0, damage - self.magic_defense)
        else:
            raise ValueError("damage_type must be 'physical' or 'magic'")
        
        self.health -= effective_damage
        if self.health < 0:
            self.health = 0
        return effective_damage

    def is_alive(self) -> bool:
        """Checks if the character is still alive (health > 0)."""
        return self.health > 0
    
    def heal(self, amount: int) -> int:
        """Heals the character by a specified amount, ensuring that health does not exceed max_health."""
        self.health += amount
        if self.health > self.max_health:
            self.health = self.max_health
        return self.health
    
    def attack(self, target: 'Character', damage_type: str = "physical") -> int:
        """Calculates and applies damage to a target character based on the attack type."""
        pass