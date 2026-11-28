import logging
from argparse import Namespace

from .blocks import AnalysisBlocks
from .rms import AnalysisRMS


def main(args: Namespace):
    log = logging.getLogger(__name__)
    log.debug(f"analysis main: {args}")

    AnalysisRMS(args.file, args.file)

    if args.blocks:
        AnalysisBlocks(args.file, args.file)
