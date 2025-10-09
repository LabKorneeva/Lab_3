from units.base_unit import Unit
from units.infantry import Swordsman

class Necromancer(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=80, armor=4, attack=12, movement=2, position=position)
        
    def get_symbol(self):
        return 'N'
    
    def raise_skeleton(self, position):
        # Создает слабого скелета
        skeleton = Swordsman(position)
        skeleton.health = 40
        skeleton.max_health = 40
        skeleton.attack = 8
        skeleton.armor = 2
        return skeleton