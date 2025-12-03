"""
Sistema centralizado de logging para pruebas automatizadas.
Registra pasos clave, errores y eventos importantes en archivos y consola.
"""
import logging
import os
import sys
from datetime import datetime
from logging.handlers import RotatingFileHandler


class LoggerSetup:
    """Configuración centralizada de logging para el proyecto de pruebas."""
    
    _loggers = {}
    
    @staticmethod
    def setup_logger(name: str, log_folder: str = "logs", level=logging.DEBUG) -> logging.Logger:
        """
        Configura y retorna un logger con formato consistente.
        
        Args:
            name: Nombre del logger (generalmente __name__)
            log_folder: Carpeta donde guardar logs (default: logs)
            level: Nivel de logging (DEBUG, INFO, WARNING, ERROR)
            
        Returns:
            Logger configurado
        """
        # Si ya existe, retornar el existente
        if name in LoggerSetup._loggers:
            return LoggerSetup._loggers[name]
        
        # Crear directorio de logs si no existe
        os.makedirs(log_folder, exist_ok=True)
        
        # Crear logger
        logger = logging.getLogger(name)
        logger.setLevel(level)
        
        # Evitar handlers duplicados
        if logger.handlers:
            return logger
        
        # Formato de logs
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Handler para archivo (rotativo: máx 10MB, máx 5 archivos)
        log_file = os.path.join(log_folder, f"test_execution_{datetime.now().strftime('%Y%m%d')}.log")
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=10_485_760,  # 10 MB
            backupCount=5
        )
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
        # Handler para consola (solo INFO y superior)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        
        # Formato simplificado para consola (sin emojis para Windows)
        console_formatter = logging.Formatter(
            '%(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
        
        # Guardar logger en caché
        LoggerSetup._loggers[name] = logger
        
        return logger
    
    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        """Obtiene un logger existente o crea uno nuevo."""
        if name not in LoggerSetup._loggers:
            return LoggerSetup.setup_logger(name)
        return LoggerSetup._loggers[name]
