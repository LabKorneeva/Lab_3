from .base_unit import Unit

class Swordsman(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=100, armor=10, attack=15, movement=2, position=position)
        
    def get_symbol(self):
        return 'S'

class Spearman(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=90, armor=5, attack=20, movement=2, position=position)
        
    def get_symbol(self):
        return 'P'