#!/usr/bin/env -S uv run --script

# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

from collections import Counter
import math
from pathlib import Path


def main(input):
    print(">> {}".format(input))

    with open(Path(__file__).parent / input) as f:
        ids = [int(line.rstrip()) for line in f]

    # Collections.Counter was a fortunate find in the Python docs.
    # Especially since it already includes .most_common()!
    counts = Counter(ids)

    top_3_pairs = counts.most_common(3)
    top_3 = [pair[0] for pair in top_3_pairs]
    product = math.prod(top_3)
    print("sum of three most common IDs: {}".format(product))

    bottom_3_pairs = counts.most_common()[-3:]
    bottom_3 = [pair[0] for pair in bottom_3_pairs]
    product = math.prod(bottom_3)
    print("sum of three least common IDs: {}".format(product))


main("test-input.txt")
main("input.txt")
