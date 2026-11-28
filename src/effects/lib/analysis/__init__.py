import logging
from argparse import Namespace

from effects.internal.utils.append_to_file_name import append_to_file_name

from .blocks import AnalysisBlocks
from .rms import AnalysisRMS


# TODO: is there a way to get typed namespaces here?
def main(args: Namespace):
    log = logging.getLogger(__name__)
    log.debug(f"analysis main: {args}")

    input = args.input
    output = args.output or append_to_file_name(input, "-out")

    log.debug(f'writing to\n\tinput: {input}\n\toutput: {output}')

    if args.blocks:
        AnalysisBlocks(input, output).execute()
    else:
        AnalysisRMS(input, output).execute()
