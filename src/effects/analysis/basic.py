import numpy as np
import soundfile as sf

from effects.base import Effect


class Basic(Effect):
    def blocks(self) -> list[sf.AudioData]:
        blocks = sf.blocks(self.input, blocksize=1024, overlap=512)

        with open(self.output, "+w") as fd:
            fd.writelines([str(b) for b in blocks])

        return list(blocks)

    def rms(self):
        blocks = self.blocks()
        rms = [np.sqrt(np.mean(block**2)) for block in blocks]

        with open(self.output, "+w") as fd:
            fd.writelines([str(v) for v in rms])

        return rms
