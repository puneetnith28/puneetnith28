"""Fetches the public GitHub numbers shown on the profile."""

import json
import os
import urllib.request
from dataclasses import asdict, dataclass

API_URL = "https://api.github.com/graphql"
TIMEOUT_SECONDS = 30
UPSTREAM_ORGS = ("jitsi", "openfoodfacts", "nodejs", "webpack", "jenkins-infra")


class StatsError(RuntimeError):
    """GitHub did not return usable numbers."""


@dataclass(frozen=True)
class Week:
    start: str
    count: int


@dataclass(frozen=True)
class Stats:
    contributions: int
    active_days: int
    total_days: int
    weeks: tuple[Week, ...]
    merged: dict[str, int]
    merged_total: int
    issues_opened: int
    commits: int

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2) + "\n"

    @classmethod
    def from_json(cls, raw: str) -> "Stats":
        data = json.loads(raw)
        return cls(**{**data, "weeks": tuple(Week(**week) for week in data["weeks"])})


def build_query(login: str) -> str:
    searches = " ".join(
        f'org{i}: search(type: ISSUE, query: "author:{login} is:pr is:merged is:public org:{org}") {{ issueCount }}'
        for i, org in enumerate(UPSTREAM_ORGS)
    )
    totals = (
        f'allMerged: search(type: ISSUE, query: "author:{login} is:pr is:merged is:public") {{ issueCount }} '
        f'issues: search(type: ISSUE, query: "author:{login} is:issue is:public") {{ issueCount }}'
    )
    return (
        f'{{ user(login: "{login}") {{ contributionsCollection {{ totalCommitContributions contributionCalendar {{ totalContributions '
        f"weeks {{ firstDay contributionDays {{ contributionCount }} }} }} }} }} {searches} {totals} }}"
    )


def parse(payload: dict) -> Stats:
    if payload.get("errors"):
        raise StatsError("; ".join(error.get("message", "unknown error") for error in payload["errors"]))
    try:
        data = payload["data"]
        collection = data["user"]["contributionsCollection"]
        calendar = collection["contributionCalendar"]
        days = [day["contributionCount"] for week in calendar["weeks"] for day in week["contributionDays"]]
        weeks = tuple(
            Week(week["firstDay"], sum(day["contributionCount"] for day in week["contributionDays"]))
            for week in calendar["weeks"]
        )
        merged = {org: data[f"org{i}"]["issueCount"] for i, org in enumerate(UPSTREAM_ORGS)}
        totals = (data["allMerged"]["issueCount"], data["issues"]["issueCount"], collection["totalCommitContributions"])
    except (KeyError, TypeError) as error:
        raise StatsError(f"unexpected response shape: {error!r}") from error
    if not weeks:
        raise StatsError("the contribution calendar is empty")
    return Stats(calendar["totalContributions"], sum(1 for day in days if day), len(days), weeks, merged, *totals)


def fetch(login: str) -> Stats:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise StatsError("GITHUB_TOKEN is not set")
    request = urllib.request.Request(
        API_URL,
        data=json.dumps({"query": build_query(login)}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            payload = json.load(response)
    except (OSError, ValueError) as error:
        raise StatsError(f"request to GitHub failed: {error}") from error
    return parse(payload)
