import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
from config import Config

def setup_logging(log_file: str = "chatbot.log", console_output: bool = True):
    log_level = getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)
    
    formatter = logging.Formatter(Config.LOG_FORMAT)
    
    handlers = []
    
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_handler.setFormatter(formatter)
        handlers.append(console_handler)
    
    try:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=10*1024*1024,
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(log_level)
        file_handler.setFormatter(formatter)
        handlers.append(file_handler)
    except Exception as e:
        print(f"Warning: Could not set up file logging: {e}")
    
    logging.basicConfig(
        level=log_level,
        handlers=handlers,
        force=True
    )
    
    logger = logging.getLogger(__name__)
    logger.info("Logging system initialized")
    logger.info(f"Log level: {Config.LOG_LEVEL}")
    
    return logger

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
