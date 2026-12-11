import argparse
import random

import pandas as pd


def generate_random_integers(count, minimum, maximum):
    """Generate random integers and return them as a DataFrame."""

    numbers = [random.randint(minimum, maximum) for _ in range(count)]

    return pd.DataFrame({"random_integer": numbers})


def main():
    parser = argparse.ArgumentParser(
        description="Generate random integers within a specified range."
    )

    parser.add_argument(
        "--count",
        type=int,
        required=True,
        help="Number of random integers to generate.",
    )

    parser.add_argument(
        "--min",
        dest="minimum",
        type=int,
        required=True,
        help="Minimum value of the random integer range.",
    )

    parser.add_argument(
        "--max",
        dest="maximum",
        type=int,
        required=True,
        help="Maximum value of the random integer range.",
    )

    args = parser.parse_args()

    if args.count <= 0:
        parser.error("--count must be greater than zero.")

    if args.minimum > args.maximum:
        parser.error("--min cannot be greater than --max.")

    dataframe = generate_random_integers(
        args.count,
        args.minimum,
        args.maximum,
    )

    print("\nGenerated Random Integers:")
    print(dataframe.to_string(index=False))


if __name__ == "__main__":
    main()
