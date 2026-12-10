from github_user_activity.cli import CLI
from github_user_activity.services.parser import Parser


def main() -> None:
    parser = Parser()
    cli = CLI()

    parser.execute(cli.show_activity)
