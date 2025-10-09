from units.base_unit import Unit

class Knight(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=120, armor=15, attack=20, movement=4, position=position)
        
    def get_symbol(self):
        return 'K'

class Horseman(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=100, armor=8, attack=18, movement=5, position=position)
        
    def get_symbol(self):
        return 'H'