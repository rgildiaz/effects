from argparse import Namespace

from .blocks import AnalysisBlocks
from .rms import AnalysisRMS


def main(args: Namespace):
    AnalysisRMS(args.file, args.file)

    if args.blocks:
        AnalysisBlocks(args.file, args.file)
