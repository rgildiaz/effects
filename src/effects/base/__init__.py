from abc import ABC, abstractmethod
from pathlib import Path


class Effect(ABC):
    def __init__(self, input: Path, output: Path):
        self.input = input
        self.output = output

    @abstractmethod
    def execute(self) -> None:
        raise NotImplementedError()
