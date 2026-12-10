TEMPLATES = {
    "CommitCommentEvent": "Commented on a commit in {repo}",
    "CreateEvent": "Created {payload[ref_type]} in {repo}",
    "DeleteEvent": "Deleted {payload[ref_type]} in {repo}",
    "DiscussionEvent": "{payload[action]} a discussion in {repo}",
    "ForkEvent": "Forked {repo}",
    "GollumEvent": "Updated wiki in {repo}",
    "IssueCommentEvent": "Commented on issue #{payload[issue][number]} in {repo}",
    "IssuesEvent": "{payload[action]} issue #{payload[issue][number]} in {repo}",
    "MemberEvent": "{payload[action]} {payload[member][login]} in {repo}",
    "PublicEvent": "Made {repo} public",
    "PullRequestEvent": "{payload[action]} PR #{payload[pull_request][number]} in {repo}",
    "PullRequestReviewEvent": "Reviewed PR #{payload[pull_request][number]} in {repo}",
    "PullRequestReviewCommentEvent": "Commented on PR #{payload[pull_request][number]} in {repo}",
    "PushEvent": "Pushed {count} commits to {repo}",
    "ReleaseEvent": "Released {payload[release][tag_name]} in {repo}",
    "WatchEvent": "Starred {repo}",
}


def format_event(event: dict) -> str:
    template = TEMPLATES.get(event["type"], "{type} in {repo}")

    return template.format(**event).capitalize()
