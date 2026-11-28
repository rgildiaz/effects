from argparse import ArgumentParser, _SubParsersAction

from effects.lib.distortion import main


def add_subparser(parser: _SubParsersAction[ArgumentParser]):
    subparser = parser.add_parser("distortion", aliases=["d", "dist"])
    subparser.add_argument("input", help="The file to distort")
    subparser.add_argument("output", help="The output file", nargs="?")
    subparser.set_defaults(func=main)
