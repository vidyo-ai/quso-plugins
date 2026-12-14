#!/usr/bin/env bash
# Copy the quso skill that an MCP host serves into quso/skills/quso, then build
# skills/quso, the copy skills.sh installs, from it (scripts/build-skills-sh.py).
# Usage: scripts/sync-skill.sh https://mcp.quso.ai
# The host serves the skill's files as one zip at /mcp/skill/quso.zip, with
# its version stamped in. Nothing in the zip is run: it is unpacked into a
# fresh temporary folder, checked, and copied.
set -u
host="${1:?usage: scripts/sync-skill.sh https://mcp.quso.ai}"
root="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

curl -fsS --max-time 60 -o "$work/quso.zip" "$host/mcp/skill/quso.zip" || {
  echo "could not download $host/mcp/skill/quso.zip" >&2
  exit 1
}
mkdir -p "$work/x"
unzip -q "$work/quso.zip" -d "$work/x" || { echo "not a zip" >&2; exit 1; }
if [ ! -f "$work/x/quso/SKILL.md" ]; then
  echo "the zip has no quso/SKILL.md" >&2
  exit 1
fi
if grep -q '{{SKILL_VERSION}}' "$work/x/quso/SKILL.md"; then
  echo "the skill's version is not stamped" >&2
  exit 1
fi
rm -rf "$root/quso/skills/quso"
cp -R "$work/x/quso" "$root/quso/skills/quso"
grep -o 'This skill is version [0-9a-f]*' "$root/quso/skills/quso/SKILL.md"
python3 "$root/scripts/build-skills-sh.py" || exit 1
echo "Copied. Raise version in quso/plugin.json and quso/.claude-plugin/plugin.json."
