import logging
from argparse import Namespace

from effects.internal.utils.append_to_file_name import append_to_file_name

from .distortion import Distortion


def main(args: Namespace):
    log = logging.getLogger(__name__)
    log.debug(f"distortion main: {args}")

    output = args.output or append_to_file_name(args.input)
    Distortion(args.input, output).execute()
