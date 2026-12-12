# Metrikia Plugin: Architecture

How the plugin is built: its parts, how a skill runs, and how it talks to the Metrikia MCP server. The server itself is described by what it lists to your client ([TOOLS-REFERENCE.md](TOOLS-REFERENCE.md)) and by its commitments ([SECURITY.md](SECURITY.md)).

## Overview

```
You
 |  a question, or /metrikia:<skill>
 v
Claude Code, Cowork, a chat on claude.ai, or Cursor
 |  skills and sub-agents of the plugin (text files)
 |  your other tools, for instance the one of an ad platform
 v
Metrikia MCP server (https, OAuth 2.1)
 |  read tools, write tools, Metrikia Assistant, agents open to your account
 v
Your Metrikia account
```

The plugin runs no code of its own: no hook, no script. Skills and sub-agents are text that the client reads. The directory of Claude takes a plugin of an organization that is not Verified only on these terms.

## Structure

```
metrikia-claude-plugin/
|-- .claude-plugin/
|   +-- marketplace.json     # Marketplace listing, its plugin is ./plugin
|-- .cursor-plugin/
|   +-- plugin.json          # Cursor manifest, pointing into plugin/
|-- plugin/                  # The plugin: what the directory of Claude installs
|   |-- .claude-plugin/
|   |   |-- plugin.json      # Manifest for Claude
|   |   +-- icon.png         # Icon of the listing (512 px, read once), named by `icon` in the manifest
|   |-- .mcp.json            # The Metrikia MCP server
|   |-- skills/<name>/
|   |   |-- SKILL.md         # The skill, with its own pages when it needs them
|   |   +-- references/      # Copies of the shared pages, written by a script
|   |-- references/
|   |   |-- working-method.md  # The method every skill and sub-agent follows
|   |   +-- errors.md        # What to do when a call is refused or comes back empty
|   |-- agents/
|   |   |-- media-buyer.md   # Sub-agent: budgets and ads
|   |   +-- growth-analyst.md  # Sub-agent: from the click to the sale
|   |-- README.md            # The page of the plugin
|   +-- LICENSE
|-- scripts/
|   |-- sync-references.sh   # Writes the copies of plugin/references/, or checks them
|   +-- bump-version.sh      # Writes the version in the three manifests
|-- tests/
|   +-- skills/              # What every skill, page and manifest holds, and what the directory refuses
|-- docs/
|-- README.md                # For the people who work on the repository
|-- CHANGELOG.md
+-- LICENSE
```

## MCP server registration

In `.mcp.json`, at the root of the plugin: Claude Code, Cowork and claude.ai read it there. Cursor has the same server in its own manifest.

```json
{
  "mcpServers": {
    "metrikia": {
      "type": "http",
      "url": "https://mcp.metrikia.io/api/v1/mcp",
      "timeout": 180000
    }
  }
}
```

No key and no header is declared: the client negotiates OAuth 2.1 when the user connects. The URL is the same everywhere, so a person who has both the connector of claude.ai and the plugin sees one set of tools. The `timeout` leaves an agent the time to read the account before it answers. It is a limit in milliseconds, per call, and changes nothing for the other tools, which answer in seconds.

## How a skill runs

A skill is a markdown file that says what to ask, what to read and what to deliver. Three levels of text, loaded when needed:

1. **The description** is always in view. It says when to use the skill, never how.
2. **The skill** is read when it runs: its question, its reads, its way of working without an agent, its delivery.
3. **The working method** is read once per session, and a page such as `errors.md` or `funnel.md` only when the case comes up.

Every page a skill reads is in its own folder, and the skill names it by its path from that folder. A chat on claude.ai loads the folder of a skill and nothing else, so `scripts/sync-references.sh` copies `plugin/references/` into each one. The body of a skill also holds the three rules that matter most, for a client that cannot open the page. A skill uses no plugin variable: a client that does not know it would show its name instead of its value.

```
1. Look at the tool list
     |-- the agent of the skill is listed  --> ask it one question
     |-- another agent is listed           --> ask that one
     |-- no agent is listed                --> read tools, and say what is missing
     +-- no Metrikia tool is listed        --> say it and stop, the plugin page says how to connect
2. Read only what must be shown
3. Answer on one screen: what is true, what changed, what explains it, what to decide
4. The user decides, line by line
```

The plugin holds the method. Thresholds, benchmarks and rules of thumb are not in it: the agents of Metrikia apply theirs to the data of the account, on the server. See [ADR-002](adr/ADR-002-skill-design-philosophy.md).

## Skills, sub-agents, agents of Metrikia

| | Where it runs | What it does |
|---|---|---|
| Skill | Your client | One analysis, one screen, one decision |
| Sub-agent | Your client, in its own context | A longer piece of work. Hands back the lines to decide and the conversations opened with the agents |
| Agent of Metrikia | The server | Reads the account and answers a question. Listed when your account has access to it |

## No session start

The plugin has no hook since 2.5.0. The directory of Claude refuses every hook, and every script, from an organization that is not Verified. The skills say when to use them in their description, and the server says what its tools do.

## Where it runs

| Client | Manifest | What it loads |
|----------|----------|-------|
| Claude Code | `plugin/.claude-plugin/plugin.json`, `plugin/.mcp.json` | Skills, sub-agents, server |
| Cowork | The same | Skills, sub-agents. The server from the Connectors tab of the plugin |
| Chat on claude.ai | The same | Skills. The server from the Connectors tab of the plugin |
| Cursor | `.cursor-plugin/plugin.json` | Same server, same skills and sub-agents |

They read the same files. A sub-agent opens the skill closest to its work and reads the method that skill points to.

## Extending

- **The dashboard**: the page is the HTML inside the fence of `plugin/skills/dashboard/assets/dashboard-page.md`. Claude puts the data in it and works out the fields `data-format.md` names. No program checks it: the page says that its cross-checks did not run. The page wears the colours of Metrikia and draws its cube itself: it fetches no font and no image.
- **A skill**: add `plugin/skills/<name>/SKILL.md`, then run `./scripts/sync-references.sh`. Its description says when to use it. Its body points to `references/working-method.md` and `references/errors.md`, and holds one question, the reads it needs, the way to work without an agent and what to deliver. List it in `plugin/README.md` and in the skills guide, then run `python3 -m unittest discover -s tests/skills`: it refuses a tool the server does not list and a skill listed nowhere.
- **An agency skill**: it finds the clients with `list_clients`, names one in `tenant` on every call, counts its calls against the limits of the server before it starts, and asks an agent of a client only on request, since the client pays for it.
- **A shared page**: edit it in `plugin/references/`, then run the same script. `--check` refuses a copy that differs.
- **A sub-agent**: add `plugin/agents/<name>.md`. It opens the skill closest to its work to read the working method, and holds no variable.
- **What the directory of Claude refuses**: a page of `plugin/` other than `plugin/README.md` holds no step to connect or set up the plugin, no command of an app, no web address, no email address and no variable. It holds no word the directory reads as a bare domain either: a name, a dot, then a real top-level domain, outside a path. A page is named by its path in the skill (`references/errors.md`) or in words, never by its file name alone, and the dashboard page reads a field named like a top-level domain through its `prop` helper. The list of top-level domains of IANA sits next to the tests (`tests/skills/top-level-domains.txt`). The manifests hold an address in a link field only. No file of `plugin/`, its own page included, holds the name of a hook as a whole word (a sentence never opens on Stop, a heading is never Setup), a word that opens on two hyphens (the dashboard page writes each colour as its value and names no variable), a character code, or a sentence that tells to start an agent. The directory lists five files at most for one reason, so one refusal can hide another: read its whole policy before a release. The skills tests refuse the rest.
- **A tool**: the server lists it and sends its schema, which a skill reads at call time. When the server changes, rebuild `tests/skills/mcp-server-tools.json` from its code, then list the tool in `plugin/README.md` and in the tools reference: the skills tests check that the three agree, tool by tool and argument by argument.
