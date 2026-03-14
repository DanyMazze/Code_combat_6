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

    def can_use_ability(self) -> bool:
        pass


    def use_ability(self, target: Enemy = None):
        pass


