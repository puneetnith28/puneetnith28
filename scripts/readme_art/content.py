"""The words on the profile. Edit this file to change what the panels say."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    tags: tuple[str, str]
    summary: str


@dataclass(frozen=True)
class Upstream:
    org: str
    name: str
    summary: str


PROJECTS = (
    Project("pala", "Pala", ("AWS serverless", "IoT"),
            "Field-level frost alerts for potato farmers in Uttar Pradesh, sent in Hindi by text and voice."),
    Project("bedrock", "Bedrock", ("TypeScript", "AI agents"),
            "A local-first control plane for running and supervising AI coding agents, with human approval."),
    Project("loopback", "Loopback", ("TypeScript", "GitHub"),
            "A merge gate for AI-written fixes. Nothing merges until a person approves that exact commit."),
    Project("finora", "Finora", ("Python", "Next.js"),
            "Education-loan readiness for students going abroad, with calculations they can check."),
)

UPSTREAMS = (
    Upstream("jitsi", "Jitsi Meet", "Crash fixes, state bugs and unit tests"),
    Upstream("openfoodfacts", "Open Food Facts", "Search, facets and localisation"),
    Upstream("nodejs", "Node.js doc-kit", "Theme toggle hydration fix"),
    Upstream("webpack", "webpack doc-kit", "Blog excerpt layout fix"),
    Upstream("jenkins-infra", "Jenkins", "Website build script refactor"),
    Upstream("fossasia", "FOSSASIA", "Scrum Helper wording fixes"),
)

STACK = (
    ("Languages", ("C++", "Python", "JavaScript", "TypeScript")),
    ("Frontend", ("React", "Next.js", "Tailwind CSS")),
    ("Backend", ("Node.js", "Express", "FastAPI", "MongoDB", "Firebase")),
    ("Shipping", ("AWS", "Docker", "GitHub Actions", "Vercel", "Netlify")),
)

ABOUT_LEAD = "Pre-final year Computer Science student at NIT Hamirpur."
ABOUT_BODY = (
    "I learn by building real products and by fixing bugs in projects other people depend on. "
    "Right now I am going deep on data structures and algorithms in C++."
)

BUTTONS = (("email", "Email me", True), ("linkedin", "LinkedIn", False),
           ("portfolio", "Portfolio", False), ("instagram", "Instagram", False))
