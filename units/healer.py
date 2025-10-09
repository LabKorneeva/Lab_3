from units.base_unit import Unit

class Healer(Unit):
    def __init__(self, position=(0, 0)):
        super().__init__(health=60, armor=2, attack=5, movement=3, position=position)
        self.heal_power = 20
        
    def get_symbol(self):
        return 'H'
    
    def heal_unit(self, target_unit):
        if self.alive and target_unit.alive:
            target_unit.heal(self.heal_power)
            return f"Healed {target_unit.__class__.__name__} for {self.heal_power} HP"
        return "Cannot heal"