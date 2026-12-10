from rich.console import Console
from rich.panel import Panel

from github_user_activity.services.github_manager import GithubManager
from github_user_activity.utils.cli_messages import format_event


class CLI:
    console = Console()

    def __init__(self):
        self.gm = GithubManager()  # Placeholder, will be set in the dispatcher

    def show_activity(self, username: str) -> None:
        events = self.gm.get_event_summary(username)

        if not events:
            self.console.print("[yellow]No events to display.[/yellow]")
            return

        for repo_name, event_list in events.items():
            lines = []

            for event in event_list:
                lines.append(format_event(event))  # Display all events

            card = Panel(
                "\n".join(lines),
                title=f"[bold green]Repository: {repo_name}[/bold green]",
                title_align="left",
                border_style="bright_blue",
                expand=True,
            )

            self.console.print(card)
