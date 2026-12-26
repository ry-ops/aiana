"""Aiana's words and art for site/build.py."""

import re

from kit import bubble, c, g, p, r, read, section, svg, t, table, tag, tick

SLUG = "ry-ops/aiana"
NAME = "Aiana"
TITLE = "Aiana: a memory for Claude Code that carries over between sessions"
TAGLINE = "A memory for Claude Code."
SOURCES = ["README.md"]
README = read("README.md")
VERSION = re.search(r'^version = "(.+?)"', read("pyproject.toml"), re.M).group(1)

_GROUP = {}
for _names, _what in table(section(README, "The 9 MCP tools").replace("| | |", "| Tools | What for |"))[1:]:
    for _n in re.findall(r"`(\w+)`", _names):
        _GROUP[_n] = _what
_LABEL = {
    "memory_search": "Recall",
    "memory_add": "Save",
    "session_list": "Sessions",
    "aiana_status": "Status",
    "memory_feedback": "Feedback",
}
_WRITES = {"memory_add", "preference_add", "memory_feedback"}
_first = {}
for _n, _w in _GROUP.items():
    if _w not in _first:
        _first[_w] = _LABEL[_n]
TOOLS = [
    {"name": n, "group": _first[_GROUP[n]], "kind": "write" if n in _WRITES else "read", "description": d}
    for n, d in re.findall(r'Tool\(\s*name="(\w+)",\s*description="(.+?)"', read("src/aiana/mcp/server.py"))
]
assert {x["name"] for x in TOOLS} == set(_GROUP), "README's tool table and the server disagree"
TOOLS_LEDE = "What Claude can do with its memory. The ones marked **write** save something: a memory, a preference or a rating."

DESC = (
    "Aiana gives Claude Code a memory. It records your sessions, keeps your preferences and decisions, and brings "
    f"them back in new ones. {len(TOOLS)} MCP tools, stored on your own machine, open source."
)
H1 = "Claude Code forgets. <em>Aiana remembers.</em>"
LEDE = (
    "Aiana watches your Claude Code sessions, remembers what happened, and feeds it back into new ones, so every "
    "session builds on the last instead of starting cold."
)
FACTS = [
    (str(len(TOOLS)), "tools Claude can use"),
    ("4", "storage backends it can use"),
    ("1", "command to start it in Docker"),
    ("0", "cloud accounts it needs"),
]
NAV_ASK, NAV_SAFETY = "In use", "Privacy"
ASK_RUN, ASK_H = "In use", "What does it remember?"
ASK_INTRO = (
    "Your preferences, your decisions and what happened in past sessions. Relevant memories arrive when a session "
    "starts, and Claude can look for more, or save something, while you work."
)
CHAT_LABEL = "Three requests and the tools that answer them"
CHAT = [
    (
        "Remember that I use `uv`, not `pip`.",
        ["preference_add"],
        "Saved as a preference, so later sessions can start with it.",
    ),
    (
        "What did we decide about authentication?",
        ["memory_search"],
        "Searches past conversations by meaning, not just by matching words.",
    ),
    (
        "Where did we leave this project?",
        ["memory_recall", "session_list"],
        "Pulls the context for this project and lists its recorded sessions.",
    ),
]
ASKS = []
PIPE_H = "How does a session become a memory?"
PIPE_INTRO = (
    "In four steps. Each storage backend is optional: Aiana uses the ones it finds and skips the rest."
)
PIPE = [
    ("Capture", "Claude Code's official hooks, or a file watcher in Docker, record each session.", False),
    ("Embed", "A small model on your machine (all-MiniLM-L6-v2) turns the text into vectors.", False),
    ("Store", "SQLite for full text, Qdrant for meaning, Redis for cache, and mem0 for extracted facts if you turn it on.", False),
    ("Recall", "Relevant memories are added when a session starts, and the tools find more on demand.", True),
]
CARDS_H = "Why give Claude Code a memory?"
CARDS_INTRO = "So you stop explaining the same things every morning."
CARDS = [
    (
        "Preferences stick",
        "Say it once, and it's there next time. Add one yourself with `aiana preference add`.",
    ),
    ("Search by meaning", 'Ask about "login" and find the session where you talked about authentication.'),
    (
        "Every session on record",
        "List past sessions and open any of them, from Claude or from the command line.",
    ),
    (
        "Works with what you have",
        "Run the full stack in Docker, or a minimal install with SQLite. Missing backends are skipped.",
    ),
    (
        "Rate what it recalls",
        "Tell it whether a memory helped, and review the pattern with `feedback_summary`.",
    ),
    (
        "A command line too",
        "`aiana memory search`, `aiana session list` and `aiana status` work without Claude.",
    ),
]
GROUPS = section(README, "The 9 MCP tools").replace("| | |", "| Tools | What they do |").strip()
GROUPS_RUN, GROUPS_H = "Tools", f"What are the {len(TOOLS)} tools?"
GROUPS_INTRO = "Any MCP client can use them. Point it at `aiana-mcp`, which the package installs."
SAFETY_H = "Where do my conversations go?"
SAFETY_INTRO = (
    "Into storage on your own machine. One optional part works differently, and it stays off unless you turn it on."
)
SAFETY = [
    (
        "Stored at home",
        "SQLite, Qdrant and Redis all run on your computer. There's no cloud sync and no account.",
    ),
    (
        "Your files are read-only",
        "In Docker, your Claude folder is mounted read-only, so Aiana can't change it.",
    ),
    ("mem0 is up to you", "It's off until you set `AIANA_MEM0=true`. Until then Aiana keeps to Qdrant, even if an OpenAI key is set."),
]
WARN = (
    "**Turning mem0 on sends text out.** It passes the memories it stores to OpenAI or OpenRouter, whichever key you "
    "give it. Leave it off to keep everything on your machine."
)
SETUP_H = "How do I set it up?"
SETUP_INTRO = (
    "With Docker for the full stack, or straight onto your computer. You only need one of the first two."
)


def _code(start: str) -> str:
    return next(b for b in re.findall(r"^```bash\n.*?^```$", README, re.M | re.S) if start in b)


STEPS = [
    ("With Docker", [_code("docker compose up")]),
    ("Or on your computer", [_code("aiana install")]),
    ("Everyday commands", [_code("aiana session list")]),
    ("Give Claude the tools", [re.search(r"^\*\*As an MCP server\*\*.+$", README, re.M).group(0)]),
]
_PRIV = [x for x in section(README, "Privacy").strip().split("\n\n")]
_HOW = {k: v for k, v in re.findall(r"^- \*\*(\w+)[^*]*\*\* — (.+)$", section(README, "How it works"), re.M)}
FAQ = [
    ("Does my data leave my computer?", _PRIV[0]),
    ("When does it use OpenAI?", _PRIV[1]),
    ("Does it send usage data?", _PRIV[2]),
    ("Where are my older mem0 memories?", _PRIV[3]),
    ("How does it record sessions?", _HOW["Capture"]),
    ("Do I need Qdrant and Redis?", _HOW["Store"]),
    ("How does Claude get the memories back?", _HOW["Recall"][0].upper() + _HOW["Recall"][1:]),
]
ABOUT = (
    "Aiana gives Claude Code, an AI helper for writing software, a memory. It keeps notes about what you worked on "
    "and what you like, and hands them back the next time you sit down. I don't make Claude; this is my own add-on for it."
)
LEGAL = (
    "Claude and Claude Code are made by Anthropic. This project is independent and not affiliated with them."
)
DOC_LINKS = [
    ("Architecture", "docs/ARCHITECTURE.md"),
    ("Storage", "docs/STORAGE.md"),
    ("Context injection", "docs/CONTEXT_INJECTION.md"),
    ("MCP server", "docs/MCP_SERVER.md"),
]
PROJECT_LINKS = [("Roadmap", "ROADMAP.md"), ("Security policy", "SECURITY.md")]
KEYWORDS = "Claude Code memory, MCP, Model Context Protocol, semantic search, Qdrant, SQLite, AI assistant"
OS, REQUIRES, LANGUAGE, BASED_ON = "macOS, Linux", "Python 3.10+ or Docker, and Claude Code", "Python", ""
LOST = "I don't <em>remember</em> that page."

ALT = (
    "On Monday you tell Claude you use uv, not pip, and Aiana saves it on your machine. On Friday, in a new session, "
    "Aiana hands it back and Claude runs uv add without being told again."
)


def _window(x, y, w, h, day, cls, *body):
    return g(
        cls,
        r(x, y, w, h, "card", 14),
        p(f"M{x} {y + 36}h{w}", "hair"),
        t(x + 16, y + 24, day, "mono dim", 12),
        *body,
    )


def hero_wide():
    b = _window(
        36,
        48,
        292,
        200,
        "monday · session 1",
        "s1",
        bubble(52, 98, 236, ["I use uv, not pip."]),
        tag(52, 170, "preference_add"),
        t(52, 220, "session ends", "mono dim", 12),
    )
    b += _window(
        632,
        48,
        292,
        200,
        "friday · session 2",
        "s4",
        bubble(648, 98, 236, ["Add httpx, please."]),
        g("s6", r(648, 158, 260, 34, "inkf", 8), t(662, 180, "$ uv add httpx", "mono inv", 14)),
        g("s7", tick(658, 217), t(672, 222, "no reminder needed", "mono okf", 12)),
    )
    b += (
        t(480, 84, "without Aiana", "mono dim", 12, "middle")
        + p("M344 104h252", "wire")
        + t(480, 128, "forgotten", "dim", 16, "middle")
    )
    b += g("s2", p("M182 250v62q0 22 22 22h92", "awire"))
    b += r(304, 282, 352, 122, "card", 16) + t(324, 310, "aiana · on your machine", "mono dim", 12)
    b += g("s3", r(324, 326, 200, 32, "good", 8), t(338, 347, "prefers uv over pip", "b", 14))
    b += r(324, 366, 92, 24, "slab", 6) + r(424, 366, 128, 24, "slab", 6) + r(560, 366, 72, 24, "slab", 6)
    b += (
        t(334, 382, "auth notes", "dim", 12)
        + t(434, 382, "deploy checklist", "dim", 12)
        + t(570, 382, "schema", "dim", 12)
    )
    b += g("s5", p("M656 334h100q22 0 22-22v-62", "awire"), t(796, 300, "recalled", "mono acc", 12))
    b += t(96, 300, "saved", "mono acc", 12) + c(612, 342, 5, "okfill led")
    return svg(
        960,
        440,
        "wide",
        "Aiana carries a preference from one session to the next",
        ALT,
        b.replace('class="okfill led"', 'class="okf led"'),
    )


def hero_narrow():
    b = _window(
        16,
        16,
        308,
        146,
        "monday · session 1",
        "s1",
        bubble(32, 62, 220, ["I use uv, not pip."]),
        tag(32, 132, "preference_add"),
    )
    b += g("s2", p("M170 164v34", "awire"), t(184, 186, "saved", "mono acc", 12))
    b += r(16, 200, 308, 112, "card", 16) + t(32, 226, "aiana · on your machine", "mono dim", 12)
    b += (
        g("s3", r(32, 240, 200, 32, "good", 8), t(46, 261, "prefers uv over pip", "b", 14))
        + r(32, 280, 110, 20, "slab", 6)
        + r(150, 280, 130, 20, "slab", 6)
    )
    b += g("s5", p("M170 314v34", "awire"), t(184, 336, "recalled", "mono acc", 12))
    b += _window(
        16,
        350,
        308,
        174,
        "friday · session 2",
        "s4",
        bubble(32, 396, 220, ["Add httpx, please."]),
        g("s6", r(32, 448, 276, 34, "inkf", 8), t(46, 470, "$ uv add httpx", "mono inv", 14)),
        g("s7", tick(42, 501), t(56, 506, "no reminder needed", "mono okf", 12)),
    )
    return svg(340, 540, "narrow", "Aiana carries a preference from one session to the next", ALT, b)
