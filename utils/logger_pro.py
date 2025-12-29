import logging
import os
from logging.handlers import TimedRotatingFileHandler
from colorama import Fore, Style, init

# Inicializa cores no terminal
init(autoreset=True)

class CustomLogger:
    def __init__(self, name="HL_QUANT"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Cria pasta de logs se não existir
        if not os.path.exists('logs'):
            os.makedirs('logs')

        # Handler para Ficheiro (Rotação Diária)
        file_handler = TimedRotatingFileHandler(
            f"logs/{name}.log", when="midnight", interval=1, backupCount=7
        )
        file_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(file_format)

        # Handler para Terminal (Com Cores)
        self.logger.addHandler(file_handler)

    def info(self, msg):
        print(f"{Fore.CYAN}[INFO]{Style.RESET_ALL} {msg}")
        self.logger.info(msg)

    def success(self, msg):
        print(f"{Fore.GREEN}[SUCCESS]{Style.RESET_ALL} {msg}")
        self.logger.info(f"SUCCESS: {msg}")

    def warning(self, msg):
        print(f"{Fore.YELLOW}[WARNING]{Style.RESET_ALL} {msg}")
        self.logger.warning(msg)

    def error(self, msg):
        print(f"{Fore.RED}[ERROR]{Style.RESET_ALL} {msg}")
        self.logger.error(msg)