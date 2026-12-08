# Metrikia plugin for Claude

Read your Metrikia account from Claude: ads, real sales, leads and attribution. Skills that ask the Metrikia agents open to your account, then leave the decision to you.

The plugin is the folder [`plugin/`](plugin/). Its page, with the install, the sign-in, the skills and the tools, is [plugin/README.md](plugin/README.md). The rest of this repository is for the people who work on it: the shared pages in `references/`, the documentation in `docs/`, the tests and the scripts.

Install in Claude Code:

```bash
/plugin marketplace add metrikia-io/metrikia-claude-plugin
/plugin install metrikia@metrikia-plugin
/reload-plugins
```

## For contributors

`references/` holds the pages that every skill shares, and it is their only source. A chat on claude.ai loads the folder of a skill and nothing else, so each skill carries a copy. Edit `references/`, never a copy, then:

```bash
./scripts/sync-references.sh           # write the copies
./scripts/sync-references.sh --check   # exit 1 when a skill does not stand on its own
python3 -m unittest discover -s tests/skills      # what every skill and page holds
```

The check refuses a copy that differs, is missing or has no source, a skill that does not point to its pages, and a variable or a path that only some clients resolve. The skills tests check the count, the families, the parameters and the write tools of the pages against `tests/skills/mcp-server-tools.json`, built from the code of the server. They refuse a tool the server does not list, an argument it does not take in an agency skill, a frontmatter that one client would not read, an em-dash, two clauses joined by a semicolon, the name of a persona, a skill missing from the plugin page or the skills guide, manifests that do not share one version, and a plugin folder the directory of Claude would refuse: a hook, a script, a file other than Markdown, JSON or a PNG, a page over the size budget. Run them before every commit, and `claude plugin validate plugin --strict` from a clean checkout before a release.

## License

MIT, see [LICENSE](LICENSE).
