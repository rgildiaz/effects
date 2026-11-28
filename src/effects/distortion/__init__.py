from argparse import Namespace
from pathlib import Path

from .distortion import Distortion


def main(args: Namespace):
    output = args.output if args.output else split_name(args.input)
    Distortion(args.input, output).execute()


def split_name(name: str) -> Path:
    parts = name.split(".")
    parts.insert(-2, "-1")
    return Path("".join(parts))
