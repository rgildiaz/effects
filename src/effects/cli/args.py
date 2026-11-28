import logging
from argparse import ArgumentParser, Namespace

from .subparsers import analysis, distortion

log = logging.getLogger(__name__)


def get_args() -> Namespace:
    log.debug('get_args called')

    parser = ArgumentParser("effects")
    subparsers = parser.add_subparsers(help="the effect to use", dest="effect")

    analysis.add_subparser(subparsers)
    distortion.add_subparser(subparsers)

    return parser.parse_args()
