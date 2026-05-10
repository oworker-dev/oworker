"""OWorker CLI main entrypoint package."""

VERSION = "0.1.0"


def main() -> None:
    """Run the OWorker CLI placeholder."""
    import argparse

    parser = argparse.ArgumentParser(
        prog="oworker",
        description="OWorker CLI is the command-line entrypoint for the OWorker remote delivery network.",
    )
    parser.add_argument("--version", action="store_true", help="Print the OWorker CLI version.")
    args = parser.parse_args()

    if args.version:
        print(VERSION)
    else:
        parser.print_help()

