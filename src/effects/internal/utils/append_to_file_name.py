import logging
from pathlib import Path

log = logging.getLogger(__name__)


def append_to_file_name(path: str | Path, addition: str | None = None) -> Path:
    path = Path(path)
    addition = addition or "-new"
    return path.with_stem(path.stem + addition)
