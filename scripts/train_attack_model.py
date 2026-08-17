"""Train and save the attack-type model bundle."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from military_intelligence.config import dataset_path, model_path  # noqa: E402
from military_intelligence.data import load_data  # noqa: E402
from military_intelligence.modeling import save_model_bundle, train_attack_model  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=dataset_path())
    parser.add_argument("--output", type=Path, default=model_path())
    parser.add_argument("--estimators", type=int, default=100)
    parser.add_argument("--max-depth", type=int, default=18)
    parser.add_argument(
        "--max-rows",
        type=int,
        default=100_000,
        help="Randomly sample at most this many rows; use 0 for all rows.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    frame = load_data(args.data)
    if args.max_rows and len(frame) > args.max_rows:
        frame = frame.sample(args.max_rows, random_state=42)

    bundle = train_attack_model(
        frame,
        estimators=args.estimators,
        max_depth=args.max_depth,
    )
    destination = save_model_bundle(bundle, args.output)
    size_mib = destination.stat().st_size / 1024**2
    print(f"Saved model to {destination} ({size_mib:.1f} MiB)")
    print(f"Training rows: {bundle['training_rows']:,}")
    print(f"Holdout accuracy: {bundle['accuracy']:.3f}")


if __name__ == "__main__":
    main()

