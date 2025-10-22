# neutral_objects.py
from abc import ABC, abstractmethod
from logger import game_logger

class NeutralObject(ABC):
    def __init__(self):
        self.used = False
        self.position = (0, 0)
    
    @abstractmethod
    def get_symbol(self):
        pass
    
    def __add__(self, unit):
        if not self.used:
            result = self.interact(unit)
            self.used = True
            game_logger.info(f"Unit {unit.__class__.__name__} interacted with {self.__class__.__name__}: {result}")
            return result
        return "Object already used"
    
    @abstractmethod
    def interact(self, unit):
        pass


class HealingFountain(NeutralObject):
    def get_symbol(self):
        return '+'  # Лечение
    
    def interact(self, unit):
        heal_amount = 50
        old_health = unit.health
        unit.heal(heal_amount)
        actual_heal = unit.health - old_health
        return f"Recovered {actual_heal} HP"


class ArmorSmith(NeutralObject):
    def get_symbol(self):
        return '['  # Щит / броня
    
    def interact(self, unit):
        unit.armor += 5
        return f"Armor increased by 5. Now: {unit.armor}"


class WeaponCache(NeutralObject):
    def get_symbol(self):
        return '/'  # Меч / оружие
    
    def interact(self, unit):
        unit.attack += 8
        return f"Attack increased by 8. Now: {unit.attack}"


class Trap(NeutralObject):
    def get_symbol(self):
        return 'X'  # Ловушка (как мина)
    
    def interact(self, unit):
        damage = 25
        actual_damage = unit.take_damage(damage)
        return f"Took {actual_damage} damage from trap"


class MagicAltar(NeutralObject):
    def get_symbol(self):
        return '*'  # Звезда — магия
    
    def interact(self, unit):
        unit.attack += 3
        unit.armor += 3
        if hasattr(unit, 'max_health'):
            unit.max_health += 10
            unit.health += 10
        return "All stats increased!"