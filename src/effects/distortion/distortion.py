import numpy as np
import soundfile as sf

from effects.base import Effect


class Distortion(Effect):
    def execute(self):
        data, sample_rate = sf.read(self.input)
        processed = np.tanh(data * 1.5)

        sf.write(self.output, processed, sample_rate)
