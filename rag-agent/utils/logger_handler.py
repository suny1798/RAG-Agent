import logging
import os
from utils.path_tool import get_abs_path
from datetime import datetime

# 日志保存的根目录
LOG_ROOT_DIR = get_abs_path("logs")

os.makedirs(LOG_ROOT_DIR, exist_ok=True)

# 日志的格式设置
DEFAULT_LOG_FORMAT = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
)

def get_logger(
        name: str='agent_logger',
        console_log_level: int=logging.INFO,
        file_log_level: int=logging.DEBUG,
        log_file = None,
) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加
    if logger.handlers:
        return logger
    
    # 控制台日志处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_log_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(console_handler)

    # 文件日志处理器
    if log_file is None:
        log_file = os.path.join(LOG_ROOT_DIR, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_log_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    return logger

# 快捷获取日志管理器

logger = get_logger()


if __name__ == "__main__":
    logger.debug("This is a debug message.")
    logger.info("This is an info message.")
    logger.warning("This is a warning message.")
