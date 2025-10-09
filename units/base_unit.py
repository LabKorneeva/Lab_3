from abc import ABC, abstractmethod
from instance_counter import InstanceCounter

class Unit(ABC, InstanceCounter):
    def __init__(self, health, armor, attack, movement, position=(0, 0)):
        # Инициализируем оба родительских класса
        ABC.__init__(self)
        InstanceCounter.__init__(self)
        
        self.health = health
        self.max_health = health
        self.armor = armor
        self.attack = attack
        self.movement = movement
        self.position = position
        self.alive = True
        
    @abstractmethod
    def get_symbol(self):
        pass
        
    def move(self, new_position):
        self.position = new_position
        
    def take_damage(self, damage):
        actual_damage = max(1, damage - self.armor)
        self.health -= actual_damage
        if self.health <= 0:
            self.health = 0
            self.alive = False
        return actual_damage
    
    def heal(self, amount):
        if self.alive:
            self.health = min(self.max_health, self.health + amount)
            
    def __str__(self):
        return f"{self.__class__.__name__} HP: {self.health}/{self.max_health} Pos: {self.position}"