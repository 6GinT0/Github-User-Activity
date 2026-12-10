import argparse
from collections.abc import Callable


class Parser:
    def __init__(self):
        self.parser = argparse.ArgumentParser(
            prog="github-user-activity",
            description="GitHub Activity Tracker",
        )
        self.parser.add_argument("username", type=str, help="GitHub username to fetch activity for")

    def execute(self, handler: Callable) -> None:
        args = vars(self.parser.parse_args())
        handler(**args)
