from units.base_unit import Unit

class Archer(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=70, armor=3, attack=25, movement=3, position=position)
        
    def get_symbol(self):
        return 'A'

class Crossbowman(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=65, armor=2, attack=30, movement=2, position=position)
        
    def get_symbol(self):
        return 'C'