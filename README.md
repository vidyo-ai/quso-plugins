# quso-plugins

quso.ai plugins for AI apps. The `quso/` folder is one plugin that both directories read:

| File | Read by |
|---|---|
| `quso/.claude-plugin/plugin.json`, `quso/.mcp.json` | Claude (claude.ai, Cowork, Claude Code) and Anthropic's directory |
| `quso/plugin.json` (with `extensions.com.openai`), `quso/mcp.json` | ChatGPT and OpenAI's plugin directory |
| `quso/skills/quso/`, `quso/assets/`, `quso/README.md`, `quso/LICENSE` | both |

The plugin pairs the quso.ai MCP connector (`https://mcp.quso.ai/mcp`) with the quso skill.

## Where the skill comes from

The skill's source is the quso.ai MCP server's repository (`app/mcp/distribution/skill/quso/`), and the server serves it at `/mcp/skill/quso.zip`. Do not edit `quso/skills/quso/` here: copy it from the server after a release.

```bash
scripts/sync-skill.sh https://mcp.quso.ai
```

Then raise `version` in both `plugin.json` files and open a pull request. The directories pick up each version from this repository's tracked branch.

## Check before a release

```bash
claude plugin validate ./quso
```
