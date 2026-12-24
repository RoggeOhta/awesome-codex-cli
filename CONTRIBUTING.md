# Contribution Guidelines

Thank you for contributing to Awesome Codex CLI!

## How to Contribute

1. **Found a great resource?** [Open a resource suggestion issue](https://github.com/RoggeOhta/awesome-codex-cli/issues/new/choose) using the template.
2. **Want to add it yourself?** Fork, edit `README.md`, and submit a PR. Automated checks run on every PR to verify formatting, links, and baseline quality criteria.

## Quality Standards

Every entry must meet all of the following standards:

- **Explicit Codex CLI integration** — The upstream repository `README.md` or linked documentation must clearly document Codex CLI setup or usage (e.g., `codex mcp add`, `~/.codex/`, `.codex-plugin/`, `SKILL.md`, `AGENTS.md`, `codex exec`, or Codex App Server). General AI/LLM tools that only list "Codex" among dozens of clients without concrete Codex instructions are not accepted.
- **Actively maintained** — Non-archived repositories with commits within the last 6 months (unless stable and still broadly useful).
- **Real adoption or distinct value** — GitHub repositories generally require **at least 10 stars** (exceptions may be granted for official projects from recognized organizations or genuinely unique Codex-native tools filling an uncovered gap).
- **Clear, factual description** — One concise sentence explaining what it does and why it is useful for Codex CLI users. Avoid marketing superlatives or volatile inventory counts.
- **Canonical URL and star badge** — Use the canonical `https://github.com/owner/repo` URL (no redirects, no `utm_*` / `ref=` tracking parameters) and append `![GitHub stars](https://img.shields.io/github/stars/owner/repo?style=flat-square)` for GitHub repositories.

## Format

```markdown
- [owner/repo](https://github.com/owner/repo) - One-sentence description explaining its value. ![GitHub stars](https://img.shields.io/github/stars/owner/repo?style=flat-square)
```

**Do:**
- "Desktop GUI for Codex CLI with visual session management and diff viewer."
- "Sync AGENTS.md ↔ CLAUDE.md ↔ .cursorrules. One source, all formats."
- Leave the top resource count badge (`resources-NNN-blue`) and intro total untouched in single-entry PRs; maintainers update counts during maintenance passes to avoid merge conflicts.

**Don't:**
- "A tool for Codex CLI."
- "The #1 revolutionary AI platform for every coding agent."
- Append UTM/referral parameters (`?utm_source=...`, `?ref=...`) to links.

## What We Won't Accept

- **Low-signal self-promotion** — Early `<10`-star self-submissions without clear unique Codex-native value, closed-source promotional landing pages, or SEO backlink micro-sites.
- **Redundant clones** — Tools that duplicate well-established entries already listed in the same category without meaningful differentiation.
- **Duplicates** — Check existing entries before submitting.
- **Paid products without a free tier** — Paid-only SaaS or closed-source apps without a documented free tier (clearly label free-tier/paid-usage boundaries when applicable).
- **Legacy Codex API (2021–2023) tools** — This list is strictly for OpenAI Codex CLI.

## Categories

Add entries to the most specific existing category. If no category fits, propose a new one in your PR description.

## Maintainer Review Cadence

Automated checks run on every PR to catch formatting errors, duplicates, broken/archived/stale links, and baseline criteria. Passing submissions are reviewed and merged (or consolidated into periodic maintenance batches) by maintainers.

## Star Badges

Star badges are powered by [shields.io](https://shields.io) and update automatically. Use the `flat-square` style for consistency.
