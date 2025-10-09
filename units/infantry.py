from units.base_unit import Unit
from instance_counter import InstanceCounter

class CountableUnit(Unit):
    """Базовый класс для всех юнитов с подсчетом экземпляров"""
    def __init__(self, health, armor, attack, movement, position=(0, 0)):
        Unit.__init__(self, health, armor, attack, movement, position)
        InstanceCounter.__init__(self)

class Swordsman(CountableUnit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=100, armor=10, attack=15, movement=2, position=position)
        
    def get_symbol(self):
        return 'S'

class Spearman(CountableUnit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=90, armor=5, attack=20, movement=2, position=position)
        
    def get_symbol(self):
        return 'P'