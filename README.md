# quso-plugins

quso.ai plugins for AI apps. The `quso/` folder is one plugin that both directories read:

| File | Read by |
|---|---|
| `quso/.claude-plugin/plugin.json`, `quso/.mcp.json` | Claude (claude.ai, Cowork, Claude Code) and Anthropic's directory |
| `quso/plugin.json` (with `extensions.com.openai`), `quso/mcp.json` | ChatGPT and OpenAI's plugin directory |
| `quso/skills/quso/`, `quso/assets/`, `quso/README.md`, `quso/LICENSE` | both |

The plugin pairs the quso.ai MCP connector (`https://mcp.quso.ai/mcp`) with the quso skill.

## Install the skill alone

Other coding agents (Cursor, Codex, Claude Code and more) can install only the skill with the [skills CLI](https://skills.sh):

```bash
npx skills add vidyo-ai/quso-plugins
```

The skill needs the quso.ai connector: add `https://mcp.quso.ai/mcp` to the agent and sign in, as https://quso.ai/mcp shows.

This installs `skills/quso/`, not the plugin's `quso/skills/quso/`. The two are the same skill except for 2 steps. In this copy the person connects social accounts and uploads files themselves, signed in on quso.ai, so the agent never handles a link that gives access to whoever holds it. The CLI reads `skills/` before the plugin's folder and keeps the first skill of each name.

## Where the skill comes from

The skill's source is the quso.ai MCP server's repository (`app/mcp/distribution/skill/quso/`), and the server serves it at `/mcp/skill/quso.zip`. Do not edit `quso/skills/quso/` here: copy it from the server after a release.

```bash
scripts/sync-skill.sh https://mcp.quso.ai
```

It also builds `skills/quso/` from the new files. Do not edit that folder by hand: change `scripts/build-skills-sh.py`. If the released wording moved, the script stops and names the line to update.

Then raise `version` in both `plugin.json` files and open a pull request. The directories pick up each version from this repository's tracked branch.

## Check before a release

```bash
claude plugin validate ./quso
python3 scripts/build-skills-sh.py --check
```
