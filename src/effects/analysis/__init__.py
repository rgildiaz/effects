import argparse

from effects.analysis import basic


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="The file to analyze")
    parser.add_argument(
        "--blocks",
        action="store_true",
        help="Whether to show file blocks",
        required=False,
    )

    args = parser.parse_args()

    analysis = basic.Basic(args.file)

    if args.blocks:
        print(f"Blocks: {analysis.blocks()[:50]}")

    print(f"RMS: {analysis.rms()[:50]}")
