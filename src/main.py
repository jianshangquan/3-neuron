"""CLI entry: `train` or `predict --year … --area …`."""

import argparse

from predict import predict
from train import train


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("train")
    pred = sub.add_parser("predict")
    pred.add_argument("--year", type=float, required=True)
    pred.add_argument("--area", type=float, required=True)
    args = parser.parse_args()
    if args.cmd == "train":
        train()
    else:
        predict(args.year, args.area)


if __name__ == "__main__":
    main()
