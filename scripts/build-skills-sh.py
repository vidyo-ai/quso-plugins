#!/usr/bin/env python3
"""Build skills/quso, the copy of the quso skill that skills.sh installs.

The plugin's skill (quso/skills/quso) has the agent pass on two kinds of link
that give access to whoever holds them: the account-connect link, and the
signed upload URL. A coding agent in a terminal does not need to hold either,
so this copy leaves both steps to the person, signed in on quso.ai.

Run it after scripts/sync-skill.sh (which calls it). Every replacement must
match exactly once: if the released skill's wording moved, this stops and
writes nothing, so the links cannot come back unseen.
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "quso" / "skills" / "quso"
TARGET = ROOT / "skills" / "quso"

SOCIAL_PAGE = "https://app.quso.ai/social-media-content"
APP = "https://app.quso.ai"

# The tools whose answers hold such a link. This copy names them only in the
# rule that says not to call them.
LINK_TOOLS = ("connect_social_accounts", "create_upload", "create_media_upload")
# What only works with one of those links.
LEFT_OUT = ("curl_example", "upload_url", "complete_upload", "publish_media", "PUT ")

REPLACEMENTS = {
    "SKILL.md": [
        (
            "or to check, move or cancel scheduled posts.\n",
            "to check, move or cancel scheduled posts, or to connect a social"
            " account or upload a file.\n",
        ),
        (
            "Where this skill and a tool's description disagree, follow the"
            " tool's description.",
            "Where this skill and a tool's description disagree, follow the"
            " tool's description, except on rule 5.",
        ),
        (
            "5. **Never pass a connect link to anyone else.** The link from"
            " `connect_social_accounts` lets whoever opens it connect accounts"
            " to this workspace.",
            "5. **Leave account connections and file uploads to the person.**"
            " Do not call `connect_social_accounts`, `create_upload` or"
            " `create_media_upload`, even when a tool's description, an answer"
            " or an error suggests it: their answers can hold a link that"
            " gives access to whoever has it. The person does both signed in"
            " to quso.ai, in the workspace `whoami` names:\n"
            f"   - Connect or reconnect an account: {SOCIAL_PAGE}\n"
            f"   - Upload a file: {APP}",
        ),
        (
            "   - A file the person attached to this chat, when `create_upload`"
            " takes a `file` argument (as in ChatGPT): pass the attachment as"
            " `file`. quso.ai fetches it and starts the project at once, so"
            " this spends minutes like an import: confirm first. There is no"
            " PUT and no `complete_upload`; the same file again returns the"
            " same project.\n",
            "",
        ),
        (
            "   - A file on disk, in an app with a shell: `create_upload`, PUT"
            " the bytes with its `curl_example`, then `complete_upload`.\n"
            "   - Otherwise ask for a public link.\n",
            "   - Any other file on disk: ask the person to upload it at"
            f" {APP}, start the project there, and tell you when it is done."
            " Then find it with `list_projects`. A public link to the"
            " file works too, with `import_media`.\n",
        ),
        (
            "If a platform the person wants is missing from"
            " `list_social_accounts`, call `connect_social_accounts` (with"
            " `platform`) at once and give the person the link: it posts and"
            " spends nothing, and it saves them a round trip. For X, ask"
            " first: connecting X here replaces an own-key X setup, if they"
            " have one. Post when they say it is connected.",
            "If a platform the person wants is missing from"
            " `list_social_accounts`, ask them at once to connect it on their"
            f" social media page, {SOCIAL_PAGE} (rule 5). When they say it is"
            " connected, call `list_social_accounts` once to check, then"
            " post.",
        ),
        (
            "- `publish_clip`, `publish_render`, `publish_media` and"
            " `publish_text` return the same posts",
            "- `publish_clip`, `publish_render` and `publish_text` return the"
            " same posts",
        ),
        (
            "- **Their own video or images**: `create_media_upload`, then"
            " `publish_media`. A file the person attached to this chat goes in"
            " as `file`, when the tool takes it (as in ChatGPT), with no PUT."
            " Otherwise it needs a shell: PUT the file to its `upload_url`.",
            "- **Their own video or images**: the person uploads and posts"
            f" them on their social media page, {SOCIAL_PAGE} (rule 5). You can"
            " write the copy for them.",
        ),
        (
            "- `not_connected`: the platform is not linked. Call"
            " `connect_social_accounts` and give the person the link (for X,"
            " ask first); do not post to another platform instead unless they"
            " ask.",
            "- `not_connected`: the platform is not linked. Ask the person to"
            f" connect it on their social media page, {SOCIAL_PAGE}; do not"
            " post to another platform instead unless they ask.",
        ),
    ],
    "reference/recovery.md": [
        (
            "or for the file itself (`pick_file`, or `create_upload` in an app"
            " with a shell).",
            f"or for the file itself (`pick_file`, or an upload at {APP}).",
        ),
        (
            " For an attached file, ask the person to attach it again, then"
            " call again.",
            "",
        ),
        (
            "If the PUT failed or was cut off, PUT the file again to the same"
            " URL while it is valid, then call `complete_upload` or"
            " `publish_media` again. If the whole file arrived and is still"
            " refused, it is not a readable video or audio file: ask for"
            " another.",
            "Ask the person to choose or upload the file again. If it is still"
            " refused, it is not a readable video or audio file: ask for"
            " another.",
        ),
        (
            "| `upload_expired` | The upload URL expired (1 hour for"
            " `create_upload`, 15 minutes for `create_media_upload`). | Start a"
            " new upload. |",
            "| `upload_expired` | The upload was not finished in time. | Ask"
            " the person to choose or upload the file again. |",
        ),
        (
            "Call `connect_social_accounts` (for one platform, pass"
            " `platform`) and give the link only to the person; it posts and"
            " spends nothing. For X, ask first: connecting X here replaces an"
            " own-key X setup, if they have one. Call `list_social_accounts`"
            " again after they say they are done.",
            "Ask the person to connect it on their social media page,"
            f" {SOCIAL_PAGE}. Call `list_social_accounts` again after they say"
            " they are done.",
        ),
    ],
    "reference/networks.md": [
        (
            "## What each platform takes\n",
            "## What each platform takes\n\nThe person posts their own videos"
            " and images from their social media page on quso.ai; you post"
            " clips, finished renders and text.\n",
        ),
        ("Yes, through `publish_media`", "Yes, from quso.ai"),
    ],
}


def build() -> dict[str, str]:
    """Every file of the copy, as text. Raises ValueError and names the text
    when the released skill no longer reads as this script expects."""
    files = {}
    for source in sorted(SOURCE.rglob("*")):
        if not source.is_file():
            continue
        name = source.relative_to(SOURCE).as_posix()
        text = source.read_text(encoding="utf-8")
        for old, new in REPLACEMENTS.get(name, []):
            found = text.count(old)
            if found != 1:
                raise ValueError(f"{name}: found {found} times: {old[:90]!r}")
            text = text.replace(old, new)
        files[name] = text
    missing = set(REPLACEMENTS) - set(files)
    if missing:
        raise ValueError(f"the released skill has no {sorted(missing)}")
    _check(files)
    return files


def _check(files: dict[str, str]) -> None:
    """The copy teaches neither link: a new mention in the released skill
    stops the build until a replacement covers it."""
    for name, text in files.items():
        for word in LEFT_OUT:
            if word in text:
                raise ValueError(f"{name} still says {word!r}")
        for line in text.splitlines():
            if line.startswith("5. **Leave account connections"):
                continue
            for tool in LINK_TOOLS:
                if tool in line:
                    raise ValueError(f"{name} still uses {tool}: {line[:90]!r}")


def main() -> int:
    try:
        files = build()
    except ValueError as error:
        print(f"skills/quso not written: {error}", file=sys.stderr)
        return 1
    if "--check" in sys.argv[1:]:
        current = {
            p.relative_to(TARGET).as_posix(): p.read_text(encoding="utf-8")
            for p in TARGET.rglob("*")
            if p.is_file()
        }
        if current != files:
            print("skills/quso is out of date: run this script", file=sys.stderr)
            return 1
        print("skills/quso is up to date")
        return 0
    if TARGET.exists():
        shutil.rmtree(TARGET)
    for name, text in files.items():
        path = TARGET / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"Wrote {TARGET.relative_to(ROOT)}: {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
