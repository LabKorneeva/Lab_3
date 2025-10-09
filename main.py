from game_controller import GameController
from instance_counter import InstanceCounter

def main():
    print("🎮 Запуск стратегической игры...")
    
    # Загружаем счетчик экземпляров из файла
    InstanceCounter.load_from_file()
    
    # Создаем и запускаем игру
    game = GameController(8, 8)
    game.run()
    
    # Сохраняем статистику экземпляров
    InstanceCounter._save_to_file()
    print("👋 Игра завершена!")

if __name__ == "__main__":
    main()