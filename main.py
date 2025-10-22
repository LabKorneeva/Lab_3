# main.py
from game_controller import GameController
from instance_counter import InstanceCounter

def main():
    print("🎮 Запуск стратегической игры...")
    InstanceCounter.load_from_file()
    game = GameController(8, 8)
    game.run()
    InstanceCounter.save()
    print("👋 Игра завершена!")

if __name__ == "__main__":
    main()