# landscape.py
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
        return '.'  # Точка — открытая местность

    def can_pass(self, unit):
        return True

    def affect_attack(self, unit):
        return 1.0

    def affect_movement(self, unit):
        return 1


class Forest(Landscape):
    def get_symbol(self):
        return 'T'  # Tree — дерево

    def can_pass(self, unit):
        unit_type = unit.__class__.__name__.lower()
        return 'horseman' not in unit_type and 'knight' not in unit_type

    def affect_attack(self, unit):
        if 'archer' in unit_type or 'crossbowman' in unit_type:
            return 1.2
        return 0.8

    def affect_movement(self, unit):
        return 2


class Mountain(Landscape):
    def get_symbol(self):
        return '^'  # Горка

    def can_pass(self, unit):
        unit_type = unit.__class__.__name__.lower()
        return 'swordsman' in unit_type or 'spearman' in unit_type

    def affect_attack(self, unit):
        return 1.3

    def affect_movement(self, unit):
        return 3


class Water(Landscape):
    def get_symbol(self):
        return '~'  # Волна

    def can_pass(self, unit):
        return False

    def affect_attack(self, unit):
        return 0.5

    def affect_movement(self, unit):
        return 0