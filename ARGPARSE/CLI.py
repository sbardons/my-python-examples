"Command Line Interface"

import argparse
from collections import Counter


def count_letters(s):
    return {k: v for k, v in Counter(s).items()}


parser = argparse.ArgumentParser()
parser.add_argument("letters")
args = parser.parse_known_args()

results = count_letters(args.letters)
print(results)
