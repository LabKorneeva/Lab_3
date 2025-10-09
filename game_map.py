import copy
from logger import game_logger

class GameMap:
    def __init__(self, width, height, max_objects=50):
        self.width = width
        self.height = height
        self.max_objects = max_objects
        self.objects = []
        self.grid = [[None for _ in range(width)] for _ in range(height)]
        game_logger.info(f"Created map {width}x{height}")
        
    def add_object(self, obj, x, y):
        if len(self.objects) >= self.max_objects:
            game_logger.warning("Cannot add object: map is full")
            return False
            
        if 0 <= x < self.width and 0 <= y < self.height:
            if self.grid[y][x] is None:
                obj.position = (x, y)
                self.objects.append(obj)
                self.grid[y][x] = obj
                game_logger.info(f"Added {obj.__class__.__name__} at ({x}, {y})")
                return True
        game_logger.warning(f"Cannot add object at invalid position ({x}, {y})")
        return False
    
    def remove_object(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            obj = self.grid[y][x]
            if obj:
                self.objects.remove(obj)
                self.grid[y][x] = None
                game_logger.info(f"Removed {obj.__class__.__name__} from ({x}, {y})")
                return True
        return False
    
    def move_object(self, from_pos, to_pos):
        from_x, from_y = from_pos
        to_x, to_y = to_pos
        
        if not (0 <= to_x < self.width and 0 <= to_y < self.height):
            return False
            
        obj = self.grid[from_y][from_x]
        if obj and hasattr(obj, 'move') and self.grid[to_y][to_x] is None:
            self.grid[from_y][from_x] = None
            self.grid[to_y][to_x] = obj
            obj.move((to_x, to_y))
            game_logger.info(f"Moved {obj.__class__.__name__} from {from_pos} to {to_pos}")
            return True
        return False
    
    def get_object_at(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None
    
    def copy(self):
        new_map = GameMap(self.width, self.height, self.max_objects)
        new_map.objects = copy.deepcopy(self.objects)
        new_map.grid = copy.deepcopy(self.grid)
        return new_map
    
    def display(self):
        """Простое отображение объектов на карте"""
        print("\nИгровое поле (только объекты):")
        for row in self.grid:
            row_str = ''
            for cell in row:
                if cell and hasattr(cell, 'get_symbol'):
                    row_str += cell.get_symbol() + ' '
                else:
                    row_str += '. '
            print(row_str)