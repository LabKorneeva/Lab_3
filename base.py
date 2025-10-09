from logger import game_logger

class Base:
    def __init__(self, health=500, max_units=10, position=(0, 0)):
        self.health = health
        self.max_units = max_units
        self.position = position
        self.units = []
        game_logger.info(f"Created base at {position}")
    
    def create_unit(self, unit_class, game_map):
        if len(self.units) < self.max_units:
            # Ищем свободную позицию рядом с базой
            base_x, base_y = self.position
            positions_to_try = []
            
            # Сначала пробуем все соседние клетки
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    new_x, new_y = base_x + dx, base_y + dy
                    positions_to_try.append((new_x, new_y))
            
            # Пробуем позиции в случайном порядке
            import random
            random.shuffle(positions_to_try)
            
            for new_x, new_y in positions_to_try:
                if (0 <= new_x < game_map.width and 
                    0 <= new_y < game_map.height and 
                    game_map.get_object_at(new_x, new_y) is None):
                    unit = unit_class()
                    if game_map.add_object(unit, new_x, new_y):
                        self.units.append(unit)
                        game_logger.info(f"Created {unit_class.__name__} at ({new_x}, {new_y})")
                        return unit
            
            game_logger.warning("No free positions around base")
        else:
            game_logger.warning("Maximum units reached")
        
        return None
    
    def on_unit_destroyed(self, unit):
        if unit in self.units:
            self.units.remove(unit)
            game_logger.info(f"Unit destroyed: {unit.__class__.__name__}")
    
    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            game_logger.info("Base destroyed!")
    
    def __str__(self):
        return f"Base HP: {self.health}, Units: {len(self.units)}/{self.max_units}"