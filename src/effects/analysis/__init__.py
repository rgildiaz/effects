from argparse import Namespace

from effects.analysis import basic


def main(args: Namespace):
    analysis = basic.Basic(args.file)

    if args.blocks:
        print(f"Blocks: {analysis.blocks()[:50]}")

    print(f"RMS: {analysis.rms()[:50]}")
