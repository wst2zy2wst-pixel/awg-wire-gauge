"""Write the 44-row AWG chart to standard output."""
import argparse
import sys
from . import write_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    sys.stdout.reconfigure(newline="")
    write_csv(sys.stdout)


if __name__ == "__main__":
    main()
