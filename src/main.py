"""CLI entry: ``train`` or ``predict --year … --area …``."""

from __future__ import annotations

import argparse
from typing import Literal

from predict import predict
from train import train


def main() -> None:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="cmd", required=True)
    subparsers.add_parser("train")
    predict_parser: argparse.ArgumentParser = subparsers.add_parser("predict")
    predict_parser.add_argument("--year", type=float, required=True)
    predict_parser.add_argument("--area", type=float, required=True)

    args: argparse.Namespace = parser.parse_args()
    command: Literal["train", "predict"] = args.cmd
    if command == "train":
        train()
    else:
        year: float = float(args.year)
        area: float = float(args.area)
        predict(year, area)


if __name__ == "__main__":
    main()
