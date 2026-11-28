import soundfile as sf

from ..base import Effect


class AnalysisBlocks(Effect):
    def execute(self):
        blocks = sf.blocks(self.input, blocksize=1024, overlap=512)

        with open(self.output, "+w") as fd:
            fd.writelines([str(b) for b in blocks])

        return list(blocks)
