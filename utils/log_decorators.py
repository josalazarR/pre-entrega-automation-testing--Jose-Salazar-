"""
Decoradores y utilidades para logging automático en Page Objects y pruebas.
"""
import functools
import logging
from utils.logger_setup import LoggerSetup


def log_step(logger=None):
    """
    Decorador que registra automáticamente cuando se ejecuta un paso/método.
    """
    def decorator(func):
        log_obj = logger or LoggerSetup.setup_logger(__name__)
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            args_repr = [repr(a) for a in args[1:]]
            kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
            signature = ", ".join(args_repr + kwargs_repr)
            
            func_name = func.__name__
            class_name = args[0].__class__.__name__ if args else ""
            full_name = f"{class_name}.{func_name}" if class_name else func_name
            
            log_obj.info(f"Iniciando: {full_name}({signature})")
            
            try:
                result = func(*args, **kwargs)
                log_obj.debug(f"Completado: {full_name}")
                return result
            except Exception as e:
                log_obj.error(f"Error en {full_name}: {str(e)}", exc_info=True)
                raise
        
        return wrapper
    return decorator


def log_action(action_name: str):
    """
    Decorador que registra acciones específicas durante pruebas.
    """
    def decorator(func):
        logger = LoggerSetup.setup_logger(__name__)
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"INICIANDO: {action_name}")
            try:
                result = func(*args, **kwargs)
                logger.info(f"EXITOSO: {action_name}")
                return result
            except Exception as e:
                logger.error(f"FALLIDO: {action_name} - {str(e)}", exc_info=True)
                raise
        
        return wrapper
    
    return decorator
