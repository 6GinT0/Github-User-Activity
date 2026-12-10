from collections import defaultdict

import requests


class GithubManager:
    def __init__(self):
        self.base_url = "https://api.github.com/users/{username}/events"

    def get_user_events(self, username: str):
        url = self.base_url.format(username=username, timeout=10)
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(
                f"Failed to fetch events for user {username}. Status code: {response.status_code}"
            )

    def get_event_summary(self, username: str):
        events = self.get_user_events(username)
        formatted_events = {}

        repositories = defaultdict(lambda: defaultdict(lambda: {"count": 0, "payload": None}))

        for event in events:
            repo_name = event["repo"]["name"]
            event_type = event["type"]

            group = repositories[repo_name][
                event_type
            ]  # Iguala el puntero a la estructura de datos para poder modificarla directamente
            group["count"] += 1
            if group["payload"] is None:
                group["payload"] = event["payload"]

        for repo_name, event_types in repositories.items():
            for event_type, event_data in event_types.items():
                formatted_event = {
                    "payload": event_data["payload"],
                    "type": event_type,
                    "repo": repo_name,
                    "count": event_data["count"],
                }

                formatted_events.setdefault(repo_name, []).append(formatted_event)
        return formatted_events
