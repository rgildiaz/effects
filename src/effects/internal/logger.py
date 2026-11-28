import logging
import sys

stdout_handler = logging.StreamHandler(sys.stdout)
stdout_handler.setLevel(logging.INFO)

file_handler = logging.FileHandler("effects.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)

logging.basicConfig(
    level=logging.NOTSET,
    format="%(asctime)s - %(levelname)s - %(filename)s - %(message)s",
    handlers=[stdout_handler, file_handler],
)
