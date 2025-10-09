from units import Swordsman, Spearman, Archer, Crossbowman, Knight, Horseman, Healer, Necromancer
from game_map import GameMap
from base import Base
from logger import game_logger

class GameController:
    def __init__(self, width=8, height=8):
        self.game_map = GameMap(width, height)
        self.base = Base(position=(width//2, height//2))
        self.base_position = self.base.position
        self.selected_unit = None
        self.running = True
        
    def show_main_menu(self):
        print("\n" + "="*20)
        print("    СТРАТЕГИЧЕСКАЯ ИГРА")
        print("="*20)
        print("1. Управление базой")
        print("2. Управление юнитами")
        print("3. Показать карту")
        print("4. Показать статистику")
        print("5. Выход")
        
    def show_base_menu(self):
        print("\n" + "="*20)
        print("  УПРАВЛЕНИЕ БАЗОЙ")
        print("="*20)
        print(f"Состояние базы: {self.base}")
        print("1. Создать мечника")
        print("2. Создать копейщика")
        print("3. Создать лучника")
        print("4. Создать арбалетчика")
        print("5. Создать рыцаря")
        print("6. Создать всадника")
        print("7. Создать хиллера")
        print("8. Создать некроманта")
        print("9. Назад")
    
    def show_unit_menu(self):
        print("\n" + "="*20)
        if self.selected_unit:
            print(f" УПРАВЛЕНИЕ ЮНИТОМ")
            print(f"  ({self.selected_unit.__class__.__name__})")
        else:
            print("  УПРАВЛЕНИЕ ЮНИТАМИ")
        print("="*20)
        print("1. Выбрать юнит")
        print("2. Переместить юнит")
        print("3. Атаковать")
        print("4. Исцелить (хиллер)")
        print("5. Призвать скелета (некромант)")
        print("6. Назад")
    
    def create_unit(self, unit_class):
        unit = self.base.create_unit(unit_class, self.game_map)
        if unit:
            print(f"✓ Создан {unit_class.__name__}")
            self.display_map_with_base()
        else:
            print("✗ Не удалось создать юнит")
    
    def select_unit(self):
        try:
            x = int(input("Введите X координату: "))
            y = int(input("Введите Y координату: "))
            
            unit = self.game_map.get_object_at(x, y)
            if unit and hasattr(unit, 'health'):
                self.selected_unit = unit
                print(f"✓ Выбран: {unit}")
                return True
            else:
                print("✗ Юнит не найден")
                return False
        except ValueError:
            print("✗ Ошибка: введите числовые координаты")
            return False
    
    def move_unit(self):
        if not self.selected_unit:
            print("✗ Сначала выберите юнит")
            return
            
        try:
            x = int(input("Введите новую X координату: "))
            y = int(input("Введите новую Y координату: "))
            
            if self.game_map.move_object(self.selected_unit.position, (x, y)):
                print(f"✓ Юнит перемещен в ({x}, {y})")
                self.display_map_with_base()
            else:
                print("✗ Невозможно переместить юнита")
        except ValueError:
            print("✗ Ошибка: введите числовые координаты")
    
    def run(self):
        print("🎮 Добро пожаловать в стратегическую игру!")
        print(f"📍 База расположена в позиции: {self.base_position}")
        
        while self.running:
            self.show_main_menu()
            choice = input("Выберите действие: ")
            
            if choice == '1':
                self.handle_base_management()
            elif choice == '2':
                self.handle_unit_management()
            elif choice == '3':
                self.display_map_with_base()
            elif choice == '4':
                self.show_statistics()
            elif choice == '5':
                self.running = False
                print("👋 Выход из игры...")
            else:
                print("✗ Неверный выбор")
    
    def display_map_with_base(self):
        """Отображает карту с базой"""
        print("\n🗺  Игровое поле:")
        print("   " + " ".join(str(i) for i in range(self.game_map.width)))
        base_x, base_y = self.base_position
        
        for y in range(self.game_map.height):
            row_str = f"{y}: "
            for x in range(self.game_map.width):
                if (x, y) == (base_x, base_y):
                    row_str += 'B '  # База
                else:
                    cell = self.game_map.get_object_at(x, y)
                    if cell and hasattr(cell, 'get_symbol'):
                        row_str += cell.get_symbol() + ' '
                    else:
                        row_str += '. '
            print(row_str)
        
        print("\n📖 Легенда:")
        print("B - База, S - Мечник, P - Копейщик, A - Лучник, C - Арбалетчик")
        print("K - Рыцарь, H - Всадник, L - Хиллер, N - Некромант")
        print(f"\n🏰 {self.base}")
    
    def handle_base_management(self):
        while True:
            self.show_base_menu()
            choice = input("Выберите действие: ")
            
            unit_creators = {
                '1': Swordsman, '2': Spearman, '3': Archer,
                '4': Crossbowman, '5': Knight, '6': Horseman,
                '7': Healer, '8': Necromancer
            }
            
            if choice in unit_creators:
                self.create_unit(unit_creators[choice])
            elif choice == '9':
                break
            else:
                print("✗ Неверный выбор")
    
    def handle_unit_management(self):
        while True:
            self.show_unit_menu()
            choice = input("Выберите действие: ")
            
            if choice == '1':
                self.select_unit()
            elif choice == '2':
                self.move_unit()
            elif choice == '3':
                self.attack()
            elif choice == '4':
                self.heal()
            elif choice == '5':
                self.raise_skeleton()
            elif choice == '6':
                break
            else:
                print("✗ Неверный выбор")
    
    def attack(self):
        if not self.selected_unit:
            print("✗ Сначала выберите юнит")
            return
            
        try:
            x = int(input("Введите X координату цели: "))
            y = int(input("Введите Y координату цели: "))
            
            target = self.game_map.get_object_at(x, y)
            if target and hasattr(target, 'take_damage'):
                damage = self.selected_unit.attack
                actual_damage = target.take_damage(damage)
                print(f"⚔ Нанесено {actual_damage} урона")
                if not target.alive:
                    print(f"💀 {target.__class__.__name__} уничтожен!")
                    self.game_map.remove_object(x, y)
                    if hasattr(self.base, 'on_unit_destroyed'):
                        self.base.on_unit_destroyed(target)
            else:
                print("✗ Цель не найдена или не может быть атакована")
        except ValueError:
            print("✗ Ошибка: введите числовые координаты")
    
    def heal(self):
        if not self.selected_unit or not isinstance(self.selected_unit, Healer):
            print("✗ Сначала выберите хиллера")
            return
            
        try:
            x = int(input("Введите X координату цели: "))
            y = int(input("Введите Y координату цели: "))
            
            target = self.game_map.get_object_at(x, y)
            if target and hasattr(target, 'heal'):
                result = self.selected_unit.heal_unit(target)
                print(f"❤ {result}")
            else:
                print("✗ Цель не найдена")
        except ValueError:
            print("✗ Ошибка: введите числовые координаты")
    
    def raise_skeleton(self):
        if not self.selected_unit or not isinstance(self.selected_unit, Necromancer):
            print("✗ Сначала выберите некроманта")
            return
            
        try:
            x = int(input("Введите X координату для скелета: "))
            y = int(input("Введите Y координату для скелета: "))
            
            skeleton = self.selected_unit.raise_skeleton((x, y))
            if self.game_map.add_object(skeleton, x, y):
                print("💀 Скелет призван!")
                self.display_map_with_base()
            else:
                print("✗ Не удалось призвать скелета")
        except ValueError:
            print("✗ Ошибка: введите числовые координаты")
    
    def show_statistics(self):
        from instance_counter import InstanceCounter
        counts = InstanceCounter.get_instance_count()
        print("\n📊 СТАТИСТИКА ЭКЗЕМПЛЯРОВ")
        print("="*30)
        for class_name, count in counts.items():
            print(f"{class_name}: {count}")
        print(f"\nВсего объектов на карте: {len(self.game_map.objects)}")
        print(f"Состояние базы: {self.base}")