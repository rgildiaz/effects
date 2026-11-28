from argparse import ArgumentParser, _SubParsersAction

from effects.lib.analysis import main


def add_subparser(parser: _SubParsersAction[ArgumentParser]):
    subparser = parser.add_parser("analysis", aliases=["a"])
    subparser.add_argument("input", help="The file to analyze")
    subparser.add_argument("output", help="the output file for analysis", nargs="?")
    subparser.add_argument(
        "--blocks",
        action="store_true",
        help="Whether to show file blocks",
        required=False,
    )
    subparser.set_defaults(func=main)
