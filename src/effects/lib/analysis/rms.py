import numpy as np

from ..base import Effect
from .blocks import AnalysisBlocks


class AnalysisRMS(Effect):
    def execute(self):
        blocks = AnalysisBlocks(self.input, self.output).execute()
        rms = [np.sqrt(np.mean(block**2)) for block in blocks]

        with open(self.output, "+w") as fd:
            fd.writelines([str(v) for v in rms])
