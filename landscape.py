from abc import ABC, abstractmethod
from logger import game_logger

class Landscape(ABC):
    @abstractmethod
    def get_symbol(self):
        pass
    
    @abstractmethod
    def can_pass(self, unit):
        pass
    
    @abstractmethod
    def affect_attack(self, unit):
        pass
    
    @abstractmethod
    def affect_movement(self, unit):
        pass

class Grass(Landscape):
    def get_symbol(self):
        return 'G'
    
    def can_pass(self, unit):
        return True
    
    def affect_attack(self, unit):
        return 1.0
    
    def affect_movement(self, unit):
        return 1

class Forest(Landscape):
    def get_symbol(self):
        return 'F'
    
    def can_pass(self, unit):
        # Конница не может проходить через лес
        unit_type = unit.__class__.__name__.lower()
        return 'horseman' not in unit_type and 'knight' not in unit_type
    
    def affect_attack(self, unit):
        # Лучники получают бонус в лесу
        unit_type = unit.__class__.__name__.lower()
        if 'archer' in unit_type or 'crossbowman' in unit_type:
            return 1.2
        return 0.8
    
    def affect_movement(self, unit):
        return 2  # Замедление

class Mountain(Landscape):
    def get_symbol(self):
        return 'M'
    
    def can_pass(self, unit):
        # Только пехота может подниматься в горы
        unit_type = unit.__class__.__name__.lower()
        return 'swordsman' in unit_type or 'spearman' in unit_type
    
    def affect_attack(self, unit):
        return 1.3  # бонус за высоту
    
    def affect_movement(self, unit):
        return 3  # Сильное замедление

class Water(Landscape):
    def get_symbol(self):
        return 'W'
    
    def can_pass(self, unit):
        return False
    
    def affect_attack(self, unit):
        return 0.5
    
    def affect_movement(self, unit):
        return 0  # Не может двигаться