# keinaufwand skills

Run your [keinaufwand](https://keinaufwand.com) studio or school from an AI assistant (Claude, ChatGPT, Codex, Gemini CLI, Cursor, VS Code, Grok, OpenCode). This repository gives you two things:

- **the keinaufwand MCP connection** (`https://keinaufwand.com/mcp`), so the assistant can read and change your account through the keinaufwand API, only with the permissions you grant;
- **skills** that teach the assistant the everyday tasks and the rules for doing them safely.

What an assistant can do in your account, and how you stay in control: [keinaufwand.com/en/ai](https://keinaufwand.com/en/ai) ([Deutsch](https://keinaufwand.com/de/ki)).

> The keinaufwand API and MCP server are in beta.

## Skills

| Skill | For |
| --- | --- |
| `keinaufwand` | Ground rules: describe the API before writing, look up IDs, confirm before emails and deletions, idempotency keys, German and English |
| `keinaufwand-schedule` | Set up or change the weekly class schedule |
| `keinaufwand-closures` | Close for holidays, cancel a class date, staff absences |
| `keinaufwand-bookings` | Appointments, trial requests, confirmations, waiting lists |
| `keinaufwand-events` | Event listings, registering customers, events' waiting lists |
| `keinaufwand-customers` | Import, find, clean up and archive customers and leads |
| `keinaufwand-website` | Blog posts, FAQs, page titles, redirects, team page |
| `keinaufwand-billing` | Open invoices, payments, subscriptions, reports |
| `keinaufwand-staff` | Invite staff, roles, offers, archiving |

Try: *"Wir haben vom 6. bis 17. Juli Sommerferien in Zürich"*, *"Book Anna into Thursday's yoga class"*, *"Import this CSV of customers"*, *"Who hasn't paid yet?"*

### What the assistant asks you first

The skills tell the assistant to confirm before:

- anything that emails someone (booking confirmations, replies, event registrations, staff invitations, invoices);
- anything that changes your books (payments, subscriptions, invoice status);
- deleting anything;
- changes your customers will see, such as publishing a blog post or cancelling a class date.

Those writes go through their own tool, `api_send`. You can set your assistant to always ask before running it. A connection can make at most 20 sends per hour.

## Connecting

Every assistant uses the same server address and keinaufwand's own login (OAuth):

```
https://keinaufwand.com/mcp
```

When you connect, a keinaufwand page opens in your browser. Log in, choose the account, then choose **None**, **Read** or **Read and change** for each area. Tick the extra permissions (sending booking messages, invitations, invoices, changing prices) only if you want the assistant to do those things. You can't grant more than your own role allows. **Settings → Connected apps** in keinaufwand lists connections and disconnects them.

## Claude Code (plugin: MCP + skills)

In Claude Code:

```text
/plugin marketplace add codegestalt/keinaufwand-skills
/plugin install keinaufwand@keinaufwand
/reload-plugins
/mcp
```

Choose `keinaufwand` in `/mcp` and log in. To try a local checkout, use `/plugin marketplace add ./path/to/keinaufwand-skills` instead.

## Claude Desktop and claude.ai

1. **Settings → Connectors → Add custom connector**, name it `keinaufwand`, URL `https://keinaufwand.com/mcp`, then **Connect** and log in.
2. Skills: zip each folder in `plugins/keinaufwand/skills/` (for example `cd plugins/keinaufwand/skills && zip -r keinaufwand-bookings.zip keinaufwand-bookings`) and upload it under **Settings → Capabilities → Skills**. Upload `keinaufwand` (the ground rules) too.

## ChatGPT

**Plugins → Add → Add custom MCP server**, name it `keinaufwand`, URL `https://keinaufwand.com/mcp`, authentication OAuth, then **Create as a plugin** and log in. In a chat, type `@keinaufwand` to use it. ChatGPT doesn't load skill folders. Paste the ground rules from `plugins/keinaufwand/skills/keinaufwand/SKILL.md` into a project's instructions, or into a custom GPT, if you want them.

## Codex

As a plugin (MCP + skills):

```sh
codex plugin marketplace add codegestalt/keinaufwand-skills
codex plugin add keinaufwand@keinaufwand
```

Or by hand:

```sh
codex mcp add keinaufwand --url https://keinaufwand.com/mcp
codex mcp login keinaufwand
python3 scripts/install_skill.py codex
```

## Gemini CLI (extension: MCP + skills)

```sh
gemini extensions install https://github.com/codegestalt/keinaufwand-skills
```

Then run `/mcp auth keinaufwand` in Gemini CLI and log in. The extension brings the server and the skills (`/skills list` shows them).

Or by hand: add the server to `~/.gemini/settings.json`, run `/mcp auth keinaufwand`, and copy the skills with `python3 scripts/install_skill.py gemini`:

```json
{ "mcpServers": { "keinaufwand": { "httpUrl": "https://keinaufwand.com/mcp" } } }
```

## Cursor

Add the server to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project) and log in when Cursor asks:

```json
{ "mcpServers": { "keinaufwand": { "url": "https://keinaufwand.com/mcp" } } }
```

For the skills, copy the folders in `plugins/keinaufwand/skills/` into your project's rules or skills directory, or reference them from `AGENTS.md`.

## VS Code

Add the server to `.vscode/mcp.json` and log in when VS Code asks:

```json
{ "servers": { "keinaufwand": { "type": "http", "url": "https://keinaufwand.com/mcp" } } }
```

## Grok

- **grok.com:** under [Connectors](https://grok.com/connectors), choose **New Connector**, then **Custom**. Enter the server address and log in with keinaufwand.
- **Grok Business and Enterprise:** an admin first adds the connector in the xAI console, under **Grok Business → Connectors → Add Connector → Other**.
- **Grok Bot:** choose **Add a custom connector** under **Connect apps**, pick **Remote HTTPS** with the server address, and log in when asked.

Grok doesn't load skill folders.

## OpenCode

```sh
git clone https://github.com/codegestalt/keinaufwand-skills.git
cd keinaufwand-skills
python3 scripts/install_skill.py opencode
```

Then add the server to `opencode.json` and log in with `opencode mcp auth keinaufwand`:

```json
{ "mcp": { "keinaufwand": { "type": "remote", "url": "https://keinaufwand.com/mcp" } } }
```

## Other harnesses

Each skill is a plain [Agent Skills](https://agentskills.io) folder: `plugins/keinaufwand/skills/<name>/SKILL.md`. Copy the folders into your harness's skills directory (`python3 scripts/install_skill.py claude|codex|gemini|opencode` does this for those four) and connect `https://keinaufwand.com/mcp` as a remote HTTP MCP server named `keinaufwand` with OAuth.

## Help

- keinaufwand with AI assistants: https://keinaufwand.com/en/ai
- Connecting an assistant: https://keinaufwand.com/en/help/developers/connect-ai-assistant
- API guide: https://keinaufwand.com/en/help/developers/api
- API reference: https://keinaufwand.com/api
- Questions: [kontakt@keinaufwand.com](mailto:kontakt@keinaufwand.com)

## Development

```sh
python3 -m unittest discover -s tests
claude plugin validate .
```

For every release, raise the version in `plugins/keinaufwand/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `gemini-extension.json`, and add a `CHANGELOG.md` entry. The root `skills` is a link to `plugins/keinaufwand/skills`, so Gemini CLI finds the same skills.

## License

[MIT](LICENSE)
