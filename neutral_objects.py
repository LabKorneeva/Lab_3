from abc import ABC, abstractmethod

class NeutralObject(ABC):
    def __init__(self):
        self.used = False
    
    @abstractmethod
    def get_symbol(self):
        pass
    
    def __add__(self, unit):
        # Перегрузка оператора + для взаимодействия с юнитом
        if not self.used:
            result = self.interact(unit)
            self.used = True
            return result
        return "Object already used"
    
    @abstractmethod
    def interact(self, unit):
        pass

class HealingFountain(NeutralObject):
    def get_symbol(self):
        return 'F'
    
    def interact(self, unit):
        unit.heal(50)
        return f"{unit.__class__.__name__} healed by fountain"

class ArmorSmith(NeutralObject):
    def get_symbol(self):
        return 'A'
    
    def interact(self, unit):
        unit.armor += 5
        return f"{unit.__class__.__name__} armor increased"

class WeaponCache(NeutralObject):
    def get_symbol(self):
        return 'W'
    
    def interact(self, unit):
        unit.attack += 10
        return f"{unit.__class__.__name__} attack increased"

class Trap(NeutralObject):
    def get_symbol(self):
        return 'T'
    
    def interact(self, unit):
        damage = 30
        unit.take_damage(damage)
        return f"{unit.__class__.__name__} took {damage} damage from trap"