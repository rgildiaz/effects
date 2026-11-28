import soundfile as sf

from ..base import Effect


class AnalysisBlocks(Effect):
    def execute(self):
        blocks = self.get_blocks()

        with open(self.output, "w") as fd:
            fd.writelines([f'{b}\n' for b in blocks])

        return list(blocks)

    def get_blocks(self):
        return list(sf.blocks(self.input, blocksize=1024, overlap=512))
