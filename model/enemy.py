from character import Character

class Enemy(Character):
    def __init__(self, name, health, physical_attack, magic_attack=0):
        super().__init__(name, health, physical_attack, magic_attack)
