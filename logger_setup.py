"""
Logger setup cho Bot v7.5 - CLEAN CONSOLE
- File: ghi TẤT CẢ từ DEBUG (để debug sau)
- Console: chỉ hiện những gì quan trọng, gọn đẹp
"""

import logging
import logging.handlers
import os
from dotenv import load_dotenv

load_dotenv()


# ── Lọc bỏ log rác không cần thiết trên console ──────────────────────────
CONSOLE_SKIP_PHRASES = [
    "Error processing line",
    "Remainder of file ignored",
    "protobuf",
    "NoneType",
    "loader",
    "MESSAGE RAW",
    "text_len=",
    "Stealth JS loaded",
    "add_init_script",
    "Cannot setup route",
    "TabPool:",
    "tab riêng (persistent)",
    "Old msg",
    "OLD MSG",
    "Chat ",
    " not in config",
    "Cleanup done",
    "Cleanup error",
    "camoufox_minimize",
    "notify_admin",
    "history_writer",
    "Cannot write code history",
    "Cannot enqueue",
    "History queue",
    "⚠️ auto_solve error",
    "⚠️ Error finding input",
    "popup không mong muốn",
    "Đóng 0 popup",
    "close_camoufox error",
    "TASK CANCELLED",
    "[OLD MSG]",
    "⏭️ Chat",
    "⏭️ [OLD",
    "nspkg",
]

class CleanConsoleFilter(logging.Filter):
    def filter(self, record):
        msg = record.getMessage()
        for phrase in CONSOLE_SKIP_PHRASES:
            if phrase in msg:
                return False
        return True


class ColoredFormatter(logging.Formatter):
    COLORS = {
        'DEBUG':    '\033[36m',
        'INFO':     '\033[32m',
        'WARNING':  '\033[33m',
        'ERROR':    '\033[31m',
        'CRITICAL': '\033[35m',
    }
    RESET = '\033[0m'

    # Icon theo loại log
    ICONS = {
        'DEBUG':    '·',
        'INFO':     '✓',
        'WARNING':  '!',
        'ERROR':    '✗',
        'CRITICAL': '!!',
    }

    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.RESET)
        icon = self.ICONS.get(record.levelname, ' ')
        record = logging.makeLogRecord(record.__dict__)
        # Format gọn: [HH:MM:SS] ICON message
        record.levelname = f"{log_color}{icon}{self.RESET}"
        return super().format(record)


def setup_logger():
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("bot_logger")
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # ── FILE HANDLER — ghi hết để debug ──────────────────────────────────
    file_handler = logging.handlers.TimedRotatingFileHandler(
        "logs/bot_activity.log",
        when="midnight",
        interval=1,
        backupCount=30,
        encoding="utf-8",
        utc=False,
    )
    file_handler.suffix = "%Y-%m-%d"
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(
        '[%(asctime)s] [%(levelname)s] %(message)s',
        datefmt='%d/%m/%Y %H:%M:%S'
    ))

    # ── CONSOLE HANDLER — chỉ INFO+, lọc rác, format đẹp ─────────────────
    console_level_name = os.getenv("CONSOLE_LOG_LEVEL", "INFO").upper()
    console_level = getattr(logging, console_level_name, logging.INFO)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.addFilter(CleanConsoleFilter())
    console_handler.setFormatter(ColoredFormatter(
        '[%(asctime)s] %(levelname)s %(message)s',
        datefmt='%H:%M:%S'
    ))

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    logger.propagate = False
    return logger


logger = setup_logger()