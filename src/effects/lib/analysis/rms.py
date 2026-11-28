import logging

import numpy as np

from ..base import Effect
from .blocks import AnalysisBlocks

log = logging.getLogger(__name__)


class AnalysisRMS(Effect):
    def execute(self):
        blocks = AnalysisBlocks(self.input, self.output).get_blocks()

        log.info(f"blocks parsed: {len(list(blocks))}")

        rms = [np.sqrt(np.mean(block**2)) for block in blocks]

        with open(self.output, "w") as fd:
            fd.writelines([f'{v}\n' for v in rms])
