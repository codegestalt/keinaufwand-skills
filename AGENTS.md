# keinaufwand skills

This repository packages the keinaufwand MCP connection (`https://keinaufwand.com/mcp`) and agent skills for customers' assistants: a Claude Code and Codex plugin (`plugins/keinaufwand/`), a Gemini CLI extension (`gemini-extension.json`, `skills` → `plugins/keinaufwand/skills`), and plain `SKILL.md` folders for other harnesses.

## Sources of truth

The skills describe the keinaufwand API and MCP. Check a skill against these rather than writing from memory:

- `api_describe` on a live connection: the endpoints, params, fields and filters it reaches.
- The API reference: https://keinaufwand.com/api
- The guides: https://keinaufwand.com/en/help/developers/api and https://keinaufwand.com/en/help/developers/connect-ai-assistant

When they and this repo disagree, the API is right: fix the skill. The README's setup per assistant follows the connect guide.

## Releases

Every release raises the version in `plugins/keinaufwand/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `gemini-extension.json`, and adds a `CHANGELOG.md` entry. Keep this repo about the skills and the setup: no notes on keinaufwand's internals.

## Skills

- Keep them short. Each says when to use it, starts from `api_describe`, and confirms before `api_send`, deletions and anything customers see.
- Each passes an `idempotency_key` on creates and sends, and writes customer-facing text in the account's language (German by default).
- `tests/test_package_layout.py` checks the layout and these rules. Run `python3 -m unittest discover -s tests` and `claude plugin validate .` before committing.

## Testing

Test only in a keinaufwand account meant for testing. Ask before every write, name records `agent-test …`, send email only to addresses you own, delete what you create, and don't generate load.
