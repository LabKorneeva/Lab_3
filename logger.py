import logging
import os
from datetime import datetime

# Создаем папку для логов если ее нет
if not os.path.exists('logs'):
    os.makedirs('logs')

# Настраиваем логгер
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/game_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
        logging.StreamHandler()
    ]
)

game_logger = logging.getLogger('Game')