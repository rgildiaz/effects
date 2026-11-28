from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class Effect(ABC):
    def __init__(self, input: Path, output: Path):
        self.input = input
        self.output = output
        self._post_init()

    def _post_init(self):
        pass

    @abstractmethod
    def execute(self) -> Any:
        raise NotImplementedError()
