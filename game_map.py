# game_map.py
import copy
import random
from logger import game_logger
from landscape import Grass, Forest, Mountain, Water

class GameMap:
    def __init__(self, width, height, max_objects=50):
        self.width = width
        self.height = height
        self.max_objects = max_objects
        self.objects = []
        self.grid = [[None for _ in range(width)] for _ in range(height)]
        self.landscape_grid = [[None for _ in range(width)] for _ in range(height)]
        self._init_landscape()
        game_logger.info(f"Created map {width}x{height} with landscape")

    def _init_landscape(self):
        landscape_types = [Grass(), Forest(), Mountain(), Water()]
        for y in range(self.height):
            for x in range(self.width):
                if random.random() < 0.5:
                    self.landscape_grid[y][x] = Grass()
                else:
                    self.landscape_grid[y][x] = random.choice(landscape_types)

    def add_object(self, obj, x, y):
        if len(self.objects) >= self.max_objects:
            game_logger.warning("Cannot add object: map is full")
            return False
        if not (0 <= x < self.width and 0 <= y < self.height):
            game_logger.warning(f"Invalid position ({x}, {y})")
            return False
        if self.grid[y][x] is not None:
            game_logger.warning(f"Position ({x}, {y}) is occupied")
            return False
        obj.position = (x, y)
        self.objects.append(obj)
        self.grid[y][x] = obj
        game_logger.info(f"Added {obj.__class__.__name__} at ({x}, {y})")
        return True

    def remove_object(self, x, y):
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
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
        if obj is None:
            return False

        landscape = self.landscape_grid[to_y][to_x]
        if not landscape.can_pass(obj):
            game_logger.warning(f"{obj.__class__.__name__} cannot pass through {landscape.__class__.__name__}")
            return False

        if self.grid[to_y][to_x] is not None:
            return False

        self.grid[from_y][from_x] = None
        self.grid[to_y][to_x] = obj
        obj.move((to_x, to_y))
        game_logger.info(f"Moved {obj.__class__.__name__} from {from_pos} to {to_pos}")
        return True

    def get_object_at(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        return None

    def get_landscape_at(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.landscape_grid[y][x]
        return None

    def copy(self):
        new_map = GameMap(self.width, self.height, self.max_objects)
        new_map.objects = copy.deepcopy(self.objects)
        new_map.grid = copy.deepcopy(self.grid)
        new_map.landscape_grid = copy.deepcopy(self.landscape_grid)
        return new_map

    def display_with_base(self, base_position):
        print("\n🗺  Игровое поле:")
        print("   " + " ".join(str(i) for i in range(self.width)))
        base_x, base_y = base_position

        for y in range(self.height):
            row_str = f"{y}: "
            for x in range(self.width):
                if (x, y) == (base_x, base_y):
                    row_str += 'B '
                else:
                    obj = self.grid[y][x]
                    if obj and hasattr(obj, 'get_symbol'):
                        row_str += obj.get_symbol() + ' '
                    else:
                        land = self.landscape_grid[y][x]
                        row_str += land.get_symbol() + ' '
            print(row_str)

        print("\n📖 Легенда:")
        print("B - База")
        print("S - Мечник, P - Копейщик, A - Лучник, C - Арбалетчик")
        print("K - Рыцарь, H - Всадник, L - Хиллер, N - Некромант")
        print("+ - Источник, [ - Кузня, / - Арсенал, X - Ловушка, * - Алтарь")
        print(". - Трава, T - Лес, ^ - Горы, ~ - Вода")