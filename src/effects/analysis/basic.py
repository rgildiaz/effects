import sys
from pathlib import Path

import numpy as np
import soundfile as sf


class Basic:
    def __init__(self, file: Path | str):
        try:
            file = Path(file)
        except Exception as e:
            print("Cannot convert to path!")
            print(e)
            sys.exit(1)

        self.file = file

    def blocks(self) -> list[sf.AudioData]:
        blocks = sf.blocks(self.file, blocksize=1024, overlap=512)
        return list(blocks)

    def rms(self):
        blocks = self.blocks()
        rms = [np.sqrt(np.mean(block**2)) for block in blocks]
        return rms
