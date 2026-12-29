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
    Project("conduit", "Conduit", ("TypeScript", "AI agents"),
            "Runs several AI coding agents side by side and stops them before anything destructive until you approve."),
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
)

# (label, icon name in icons.json). Every entry was found in the dependencies or
# source of a repository I own or have merged pull requests in.
STACK = (
    ("Languages", (("TypeScript", "typescript"), ("JavaScript", "javascript"), ("Python", "python"), ("C++", "cplusplus"),
                   ("Kotlin", "kotlin"), ("Solidity", "solidity"), ("Rust", "rust"), ("HTML", "html5"), ("CSS", "css"))),
    ("Frontend", (("React", "react"), ("Next.js", "nextdotjs"), ("React Native", "react"), ("Svelte", "svelte"),
                  ("Redux", "redux"), ("Tailwind CSS", "tailwindcss"), ("Vite", "vite"), ("Three.js", "threedotjs"),
                  ("GSAP", "greensock"), ("Framer Motion", "framer"), ("Radix UI", "radixui"), ("TanStack Query", "reactquery"))),
    ("Backend", (("Node.js", "nodedotjs"), ("Express", "express"), ("FastAPI", "fastapi"), ("Flask", "flask"),
                 ("Socket.IO", "socketdotio"), ("Pydantic", "pydantic"), ("SQLAlchemy", "sqlalchemy"), ("Prisma", "prisma"),
                 ("Zod", "zod"), ("Electron", "electron"))),
    ("Data", (("MongoDB", "mongodb"), ("PostgreSQL", "postgresql"), ("SQLite", "sqlite"), ("Redis", "redis"),
              ("Firebase", "firebase"), ("Supabase", "supabase"))),
    ("AI and Web3", (("Claude API", "claude"), ("Gemini", "googlegemini"), ("LangChain", "langchain"),
                     ("scikit-learn", "scikitlearn"), ("pandas", "pandas"), ("Ethereum", "ethereum"))),
    ("Testing", (("Vitest", "vitest"), ("Jest", "jest"), ("Playwright", "playwright"), ("Pytest", "pytest"))),
    ("Shipping", (("AWS", "amazonwebservices"), ("Docker", "docker"), ("GitHub Actions", "githubactions"),
                  ("Vercel", "vercel"), ("Netlify", "netlify"), ("Git", "git"))),
)

BADGES = ("contributor-0", "contributor-1", "contributor-2", "contributor-3",
          "contributor-4", "supercontributor", "plant-a-tree", "one-badge-club")

HERO_LEAD = "I build products people can open, and fix the ones they already use."
HERO_ROLES = ("Full-stack developer", "Open source contributor")
HERO_STICKER = ("Pre-final", "year", "at NIT Hamirpur")
HERO_FACTS = ("Computer Science student", "India")

ABOUT_LEAD = "Pre-final year Computer Science student at NIT Hamirpur."
ABOUT_BODY = (
    "I learn by building real products and by fixing bugs in projects other people depend on. "
    "Right now I am going deep on data structures and algorithms in C++."
)

BUTTONS = (("email", "Email me", True), ("linkedin", "LinkedIn", False),
           ("portfolio", "Portfolio", False), ("instagram", "Instagram", False),
           ("live", "Open it live", True), ("code", "View code", False))
