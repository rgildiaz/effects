from argparse import Namespace

from .basic import Basic


def main(args: Namespace):
    Basic(args.file)
