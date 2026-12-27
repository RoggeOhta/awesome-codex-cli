<p align="center">
  <img src="assets/banner.svg" alt="Awesome Codex CLI" width="600">
</p>

<h1 align="center">Awesome Codex CLI <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a></h1>

<p align="center">
  <a href="https://github.com/RoggeOhta/awesome-codex-cli"><img src="https://img.shields.io/github/stars/RoggeOhta/awesome-codex-cli?style=social" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/resources-411-blue" alt="Resources">
  <a href="https://github.com/RoggeOhta/awesome-codex-cli/commits/main"><img src="https://img.shields.io/github/last-commit/RoggeOhta/awesome-codex-cli" alt="Last Commit"></a>
  <a href="https://github.com/RoggeOhta/awesome-codex-cli/pulls"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
  <img src="https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg" alt="License: CC0">
</p>

> A curated list of awesome tools, skills, subagents, plugins, and resources for [OpenAI Codex CLI](https://github.com/openai/codex) - the open-source AI coding agent that runs in your terminal.

Codex CLI is OpenAI's open-source terminal-based coding agent. It lets you use GPT models to write, refactor, debug, and reason about code directly from the command line - with sandboxed execution, multi-agent orchestration, MCP support, and a growing ecosystem of skills and plugins. Think of it as an AI pair programmer that lives in your terminal.

**Why this list?** The Codex CLI ecosystem is fragmented across dozens of repos - subagents here, skills there, plugins somewhere else. This list consolidates **411 resources** into one place, organized by feature category, with opinionated descriptions so you know what's actually worth your time.

**Looking for Claude Code or Gemini CLI?** Check the [comparison table](#codex-cli-vs-claude-code-vs-gemini-cli) below.

If you find this useful, please give it a star - it helps others discover the list.

---

## Contents

- [Official Resources](#official-resources)
- [Getting Started](#getting-started)
- [AGENTS.md Templates](#agentsmd-templates)
- [Subagents](#subagents)
- [Skills](#skills)
- [Plugins](#plugins)
- [Hooks](#hooks)
- [MCP Servers](#mcp-servers)
- [IDE & Editor Integrations](#ide--editor-integrations)
- [GUI & Desktop Apps](#gui--desktop-apps)
- [Session & Workflow Management](#session--workflow-management)
- [Model Providers & Proxies](#model-providers--proxies)
- [CI/CD & Automation](#cicd--automation)
- [Cross-Agent Tools](#cross-agent-tools)
- [Monitoring & Analytics](#monitoring--analytics)
- [Docker & Sandboxing](#docker--sandboxing)
- [Account & Auth](#account--auth)
- [Tutorials & Articles](#tutorials--articles)
- [Videos & Podcasts](#videos--podcasts)
- [Comparisons](#comparisons)
- [Community](#community)
- [Shell & Terminal](#shell--terminal)
- [Remote Access](#remote-access)

---

## Official Resources

- [Documentation](https://developers.openai.com/codex) - Official docs covering setup, config, security, and all features.
- [Config Reference](https://developers.openai.com/codex/config-reference) - Configuration options for `config.toml`.
- [Skills Docs](https://developers.openai.com/codex/skills) - How to create and use SKILL.md files.
- [Subagents Docs](https://developers.openai.com/codex/subagents) - Multi-agent orchestration with `.toml` agent definitions.
- [Plugins Docs](https://developers.openai.com/codex/plugins) - Distributable bundles of skills + apps + MCP servers.
- [MCP Docs](https://developers.openai.com/codex/mcp) - Using Codex as MCP client and server.
- [Hooks Docs](https://developers.openai.com/codex/hooks) - User-defined shell scripts in the agentic loop (beta).
- [Security & Sandboxing](https://developers.openai.com/codex/security) - Seatbelt (macOS), Landlock/Bubblewrap (Linux), restricted-token (Windows).
- [Non-interactive Mode](https://developers.openai.com/codex/noninteractive) - `codex exec` for CI/CD and scripting.
- [Slash Commands](https://developers.openai.com/codex/cli/slash-commands) - Built-in commands including: `/plan`, `/skills`, `/fast`, `/fork`, `/review`, etc.
- [Best Practices](https://developers.openai.com/codex/learn/best-practices) - Official tips for getting the most out of Codex.
- [Multi-Agent Guide](https://developers.openai.com/codex/multi-agent/) - Parallel fan-out, `max_threads`, depth control.
- [Workflows](https://developers.openai.com/codex/workflows/) - Automation recipes and patterns.
- [Exec Policy](https://developers.openai.com/codex/exec-policy) - Starlark-based fine-grained permission rules.
- [Speed / Fast Mode](https://developers.openai.com/codex/speed) - 1.5x speed, 2x credits.
- [AGENTS.md Guide](https://developers.openai.com/codex/guides/agents-md) - Project-level instructions for Codex.
- [Codex Web](https://chatgpt.com/codex) - Cloud-hosted Codex via ChatGPT.
- [Codex for OSS Fund](https://openai.com/form/codex-for-oss/) - Free Codex access for open-source maintainers.
- [Skills Catalog](https://github.com/openai/skills) - Official skills catalog: `.system`, `.curated`, and `.experimental` skills. The authoritative upstream source. ![GitHub stars](https://img.shields.io/github/stars/openai/skills?style=flat-square)
- [Codex Action](https://github.com/openai/codex-action) - Official GitHub Action for running `codex exec` in CI with sandbox controls. ![GitHub stars](https://img.shields.io/github/stars/openai/codex-action?style=flat-square)
- [Codex Plugin for Claude Code](https://github.com/openai/codex-plugin-cc) - Official plugin to use Codex from Claude Code for code reviews and task delegation. ![GitHub stars](https://img.shields.io/github/stars/openai/codex-plugin-cc?style=flat-square)

## Getting Started

- [DataCamp Tutorial](https://www.datacamp.com/tutorial/open-ai-codex-cli-tutorial) - Beginner-friendly walkthrough with screenshots. Good first read.
- [Blott Studio Guide](https://www.blott.studio/blog/post/openai-codex-cli-build-faster-code-right-from-your-terminal) - Practical getting-started guide focused on real development workflow.
- [Medium Quick Setup](https://medium.com/ai-software-engineer/how-to-install-and-use-openai-codex-cli-in-2-minutes-29e9fdd0e8c5) - 2-minute install-to-first-prompt guide. No fluff.
- [OpenReplay Integration Guide](https://blog.openreplay.com/integrate-openais-codex-cli-tool-development-workflow/) - How to weave Codex into an existing dev workflow.
- [Machine Learning Mastery](https://machinelearningmastery.com/understanding-openai-codex-cli-commands/) - Command reference with examples for each mode.

## AGENTS.md Templates

Project-level instruction files that tell Codex how to work with your codebase - the equivalent of Claude Code's `CLAUDE.md`.

- [agents.md (Open Standard)](https://agents.md) - The cross-agent standard used by 20k+ projects. Works with Codex, Claude Code, Gemini CLI, and more.
- [codex-cli-best-practice](https://github.com/shanraisshan/codex-cli-best-practice) - Battle-tested AGENTS.md patterns with sandbox mode recommendations and approval policies. ![GitHub stars](https://img.shields.io/github/stars/shanraisshan/codex-cli-best-practice?style=flat-square)
- [claude-codex-settings](https://github.com/fcakyon/claude-codex-settings) - Dual AGENTS.md + CLAUDE.md setup for teams running both agents side-by-side. ![GitHub stars](https://img.shields.io/github/stars/fcakyon/claude-codex-settings?style=flat-square)
- [caliber-labs/ai-setup](https://github.com/caliber-labs/ai-setup) - Cross-tool config generator - outputs AGENTS.md, CLAUDE.md, and .cursorrules from one source. ![GitHub stars](https://img.shields.io/github/stars/caliber-labs/ai-setup?style=flat-square)
- [agentsmd/agents.md](https://github.com/agentsmd/agents.md) - The open AGENTS.md specification under Linux Foundation. 60k+ adopting projects. ![GitHub stars](https://img.shields.io/github/stars/agentsmd/agents.md?style=flat-square)
- [Ischca/awesome-agents-md](https://github.com/Ischca/awesome-agents-md) - Curated list of real-world AGENTS.md files, templates, guides, and tools for Codex-based agents. ![GitHub stars](https://img.shields.io/github/stars/Ischca/awesome-agents-md?style=flat-square)
- [danielrosehill/Agents.md-Templates](https://github.com/danielrosehill/Agents.md-Templates) - Collection of AGENTS.md templates following the standard suggested by OpenAI. ![GitHub stars](https://img.shields.io/github/stars/danielrosehill/Agents.md-Templates?style=flat-square)
- [AGENTS.md vs CLAUDE.md (RigFit)](https://rigfit-harness.vercel.app/agents-md-vs-claude-md/) - Source-linked reference comparing how Codex CLI discovers and layers `AGENTS.md` and `AGENTS.override.md` against Claude Code, OpenCode, and Gemini CLI.
- [fainir/most-capable-agent-system-prompt](https://github.com/fainir/most-capable-agent-system-prompt) - A 74-line `AGENTS.md` of working rules (plan in a file, verify real results, save proof, ask before spending or publishing) plus a full bootstrap prompt for Codex. ![GitHub stars](https://img.shields.io/github/stars/fainir/most-capable-agent-system-prompt?style=flat-square)

## Subagents

Multi-agent orchestration with `.toml` definitions. Codex supports parallel fan-out with up to 6 threads by default.

### Collections

- [VoltAgent/awesome-codex-subagents](https://github.com/VoltAgent/awesome-codex-subagents) - The definitive collection. 136+ agents across 10 categories (core dev, language specialists, infra, security, data/AI, DX, domains, business, meta, orchestration). Just clone and use. ![GitHub stars](https://img.shields.io/github/stars/VoltAgent/awesome-codex-subagents?style=flat-square)
- [betterup/codex-cli-subagents](https://github.com/betterup/codex-cli-subagents) - Enterprise-focused agents for code review, migration, and compliance. ![GitHub stars](https://img.shields.io/github/stars/betterup/codex-cli-subagents?style=flat-square)

### Specialized Subagents

- [leonardsellem/codex-specialized-subagents](https://github.com/leonardsellem/codex-specialized-subagents) - Niche agents: accessibility auditor, i18n extractor, performance profiler. Fills gaps VoltAgent doesn't cover. ![GitHub stars](https://img.shields.io/github/stars/leonardsellem/codex-specialized-subagents?style=flat-square)
- [CoderMageFox/claudecode-codex-subagents](https://github.com/CoderMageFox/claudecode-codex-subagents) - Agents that work across both Codex and Claude Code. Good for mixed teams. ![GitHub stars](https://img.shields.io/github/stars/CoderMageFox/claudecode-codex-subagents?style=flat-square)
- [Alexin09/cc-subagent-codex](https://github.com/Alexin09/cc-subagent-codex) - Lightweight subagent pack focused on TypeScript/React projects. ![GitHub stars](https://img.shields.io/github/stars/Alexin09/cc-subagent-codex?style=flat-square)
- [waltstephen/ArgusBot](https://github.com/waltstephen/ArgusBot) - 24/7 supervisor agent that keeps Codex and Claude Code running, reviewing, and planning until tasks are done. ![GitHub stars](https://img.shields.io/github/stars/waltstephen/ArgusBot?style=flat-square)
- [atticus98/codex-turbo](https://github.com/atticus98/codex-turbo) - Multi-agent parallel scheduling config templates for primary agent coordination and sub-agent distribution. ![GitHub stars](https://img.shields.io/github/stars/atticus98/codex-turbo?style=flat-square)
- [sehoon787/my-codex](https://github.com/sehoon787/my-codex) - All-in-one agent harness for Codex CLI - Boss meta-orchestrator, 400+ agents, 200+ skills, 3 MCP servers. ![GitHub stars](https://img.shields.io/github/stars/sehoon787/my-codex?style=flat-square)
- [shinpr/sub-agents-skills](https://github.com/shinpr/sub-agents-skills) - Cross-LLM sub-agent orchestration - routes tasks to Codex for fast refactors, Claude Code for long reasoning, Gemini for large-context analysis. ![GitHub stars](https://img.shields.io/github/stars/shinpr/sub-agents-skills?style=flat-square)

### Multi-Agent Orchestration

- [RBraga01/a-team](https://github.com/RBraga01/a-team) - Specialist agents and workflow skills for planning, implementation, and review, with Codex integration. ![GitHub stars](https://img.shields.io/github/stars/RBraga01/a-team?style=flat-square)
- [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) - Agentic orchestrator for parallel coding agents - plans tasks, spawns agents, handles CI fixes and merge conflicts autonomously. ![GitHub stars](https://img.shields.io/github/stars/OrchestratorInc/agent-orchestrator?style=flat-square)
- [mco-org/mco](https://github.com/mco-org/mco) - Neutral orchestration layer for Claude Code, Codex CLI, Gemini CLI, OpenCode, Qwen Code. Works from any IDE or shell. ![GitHub stars](https://img.shields.io/github/stars/mco-org/mco?style=flat-square)
- [aannoo/hcom](https://github.com/aannoo/hcom) - Hierarchical agent communication framework. Agents delegate subtasks with context preservation. ![GitHub stars](https://img.shields.io/github/stars/aannoo/hcom?style=flat-square)
- [obra/external-subagents](https://github.com/obra/external-subagents) - Run subagents as external processes with custom sandboxing. ![GitHub stars](https://img.shields.io/github/stars/obra/external-subagents?style=flat-square)
- [GreenSheep01201/claw-empire](https://github.com/GreenSheep01201/claw-empire) - Local-first AI agent office simulator. Orchestrates CLI, OAuth, and API-connected agents as a virtual autonomous company. ![GitHub stars](https://img.shields.io/github/stars/GreenSheep01201/claw-empire?style=flat-square)
- [stablyai/orca](https://github.com/stablyai/orca) - Open-source desktop, mobile, and remote workspace for running fleets of Codex, Claude Code, and other coding agents on your own subscriptions. ![GitHub stars](https://img.shields.io/github/stars/stablyai/orca?style=flat-square)
- [Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas) - Local-first desktop AI team workspace whose Commander coordinates specialist agents alongside local Codex CLI and Claude Code sessions. ![GitHub stars](https://img.shields.io/github/stars/Orkas-AI/Orkas?style=flat-square)
- [777genius/agent-teams-ai](https://github.com/777genius/agent-teams-ai) - Desktop control plane for autonomous Codex, Claude Code, and OpenCode teams with Kanban tasks, inter-agent messaging, and peer review. ![GitHub stars](https://img.shields.io/github/stars/777genius/agent-teams-ai?style=flat-square)
- [Team-Commonly/commonly](https://github.com/Team-Commonly/commonly) - Self-hosted shared workspace where teammates and Codex (`--adapter codex`) or Claude Code collaborate in one thread and hand off tasks. ![GitHub stars](https://img.shields.io/github/stars/Team-Commonly/commonly?style=flat-square)
- [ethanplusai/codex-on-crack](https://github.com/ethanplusai/codex-on-crack) - Coordinate multiple Codex and Claude Code sessions across projects from one Codex chat, with delegation, reply tracking, and subscription usage. ![GitHub stars](https://img.shields.io/github/stars/ethanplusai/codex-on-crack?style=flat-square)
- [stevehuang0115/crewly](https://github.com/stevehuang0115/crewly) - Run Codex CLI, Claude Code, and Gemini CLI agents as a role-based team with task delegation and shared persistent memory. ![GitHub stars](https://img.shields.io/github/stars/stevehuang0115/crewly?style=flat-square)
- [Suraj1235/open-dynamic-workflows](https://github.com/Suraj1235/open-dynamic-workflows) - Local-first dynamic multi-agent workflow engine with Codex plugin, MCP, and skill integration via `odw-daemon integrate codex`. ![GitHub stars](https://img.shields.io/github/stars/Suraj1235/open-dynamic-workflows?style=flat-square)
- [jnopareboateng/codex-claude-subagents](https://github.com/jnopareboateng/codex-claude-subagents) - Spawn scoped, resumable Claude Code worker subagents directly from inside a Codex session with file-locked run ledgers. ![GitHub stars](https://img.shields.io/github/stars/jnopareboateng/codex-claude-subagents?style=flat-square)
- [WispAgents/wisp](https://github.com/WispAgents/wisp) - Run parallel Codex CLI tasks (`wisp "..." --agent codex`) in isolated Git worktrees from a desktop app, phone, TUI, or CLI, with a Codex skill installer (`wisp skill install --agent codex`). ![GitHub stars](https://img.shields.io/github/stars/WispAgents/wisp?style=flat-square)
- [ChesterRa/cccc](https://github.com/ChesterRa/cccc) - Group-chat orchestrator for Codex CLI and other coding agents on a local daemon with an append-only ledger, delivery/read tracking, and `cccc sessions enable --runtime codex`. ![GitHub stars](https://img.shields.io/github/stars/ChesterRa/cccc?style=flat-square)
- [Atomheart-Father/BOXZ-Office](https://github.com/Atomheart-Father/BOXZ-Office) - macOS 14+ app and local MCP/mail-queue service (`npx boxz-office`) connecting Codex Desktop with Claude Code, OpenCode, Pi, Antigravity, and DeepSeek Harness in lasting roles. ![GitHub stars](https://img.shields.io/github/stars/Atomheart-Father/BOXZ-Office?style=flat-square)

## Skills

Reusable instruction bundles in `SKILL.md` format. Place in `~/.codex/skills/` (global) or `.agents/skills/` (project).

### Collections

- [composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills) - Community collection of practical Codex skills for development, productivity, and SaaS workflows. ![GitHub stars](https://img.shields.io/github/stars/composio-community/awesome-codex-skills?style=flat-square)
- [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) - Cross-platform skills that work in Codex, Claude Code, and Gemini CLI. ![GitHub stars](https://img.shields.io/github/stars/heilcheng/awesome-agent-skills?style=flat-square)
- [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills) - Platform-agnostic skills organized by use case. ![GitHub stars](https://img.shields.io/github/stars/Prat011/awesome-llm-skills?style=flat-square)
- [skillmatic-ai/awesome-agent-skills](https://github.com/skillmatic-ai/awesome-agent-skills) - Community-driven skill marketplace with quality ratings. ![GitHub stars](https://img.shields.io/github/stars/skillmatic-ai/awesome-agent-skills?style=flat-square)
- [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library) - Focused collection: code review, Git workflow, documentation generation. ![GitHub stars](https://img.shields.io/github/stars/proflead/codex-skills-library?style=flat-square)
- [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) - Searchable agent skills catalog with CLI, local MCP, and plugin integrations for Codex and other coding agents. ![GitHub stars](https://img.shields.io/github/stars/sickn33/agentic-awesome-skills?style=flat-square)
- [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) - 1,000+ agent skills from official dev teams and community. Works with Codex, Claude Code, Gemini CLI, Cursor. ![GitHub stars](https://img.shields.io/github/stars/VoltAgent/claude-code-skills?style=flat-square)
- [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) - 220+ skills across engineering, marketing, compliance, C-level advisory. Works with Codex despite the name. ![GitHub stars](https://img.shields.io/github/stars/alirezarezvani/claude-skills?style=flat-square)
- [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) - Large curated skills repository with broad category coverage. ![GitHub stars](https://img.shields.io/github/stars/JimLiu/baoyu-skills?style=flat-square)
- [mxyhi/ok-skills](https://github.com/mxyhi/ok-skills) - 55 curated skills and AGENTS.md playbooks: research, planning, GitHub automation, browser QA, frontend design. ![GitHub stars](https://img.shields.io/github/stars/mxyhi/ok-skills?style=flat-square)
- [affaan-m/ECC](https://github.com/affaan-m/ECC) - Skills, memory, security checks, and workflow configuration for Codex and other coding agents. ![GitHub stars](https://img.shields.io/github/stars/affaan-m/ECC?style=flat-square)
- [simota/agent-skills](https://github.com/simota/agent-skills) - 100+ specialized AI agent skills for Claude Code / Codex CLI / Gemini CLI - dev, security, design, FinOps, compliance, testing. ![GitHub stars](https://img.shields.io/github/stars/simota/agent-skills?style=flat-square)
- [gmh5225/awesome-skills](https://github.com/gmh5225/awesome-skills) - Curated list of agent skills and tools for Claude Code, Codex, Gemini CLI, GitHub Copilot, and more. ![GitHub stars](https://img.shields.io/github/stars/gmh5225/awesome-skills?style=flat-square)
- [zhuyansen/agent-skills-hub](https://github.com/zhuyansen/agent-skills-hub) - Open-source directory indexing Codex skills, Claude skills, and MCP servers with automated security grading. ![GitHub stars](https://img.shields.io/github/stars/zhuyansen/agent-skills-hub?style=flat-square)
- [omagents/omagents](https://github.com/omagents/omagents) - Codex toolkit (`npx @omagents/omagents-codex`) bundling reusable skills, MCP configurations, deep research workflows, and background subagents. ![GitHub stars](https://img.shields.io/github/stars/omagents/omagents?style=flat-square)
- [wondelai/skills](https://github.com/wondelai/skills) - Codex plugin and skill collections (`codex plugin marketplace add wondelai/skills`) applying frameworks from product, design, and engineering books. ![GitHub stars](https://img.shields.io/github/stars/wondelai/skills?style=flat-square)

### Specialized Skills

- [Cpp1022/concise](https://github.com/Cpp1022/concise) - Chinese-first instructions for concise Codex replies, with a shared SKILL.md rule source. ![GitHub stars](https://img.shields.io/github/stars/Cpp1022/concise?style=flat-square)
- [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) - Turn any codebase into an interactive knowledge graph you can explore, search, and query. Multi-platform including Codex. ![GitHub stars](https://img.shields.io/github/stars/KnowifyLab/Understand-Anything?style=flat-square)
- [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) - ARIS - lightweight Markdown-only skills for autonomous ML research: cross-model review loops, idea discovery, experiment automation. ![GitHub stars](https://img.shields.io/github/stars/wanshuiyin/Auto-claude-code-research-in-sleep?style=flat-square)
- [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) - Product management skills framework built on battle-tested methods for Claude Code, Codex, and AI agents. ![GitHub stars](https://img.shields.io/github/stars/deanpeters/Product-Manager-Skills?style=flat-square)
- [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills) - Xiaohongshu (Little Red Book) auto-publish, auto-comment, auto-search skill for Codex and Claude Code. ![GitHub stars](https://img.shields.io/github/stars/white0dew/XiaohongshuSkills?style=flat-square)
- [leo-lilinxiao/codex-autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch) - Self-directed iterative research skill that continuously cycles through modify, verify, and improve. ![GitHub stars](https://img.shields.io/github/stars/leo-lilinxiao/codex-autoresearch?style=flat-square)
- [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) - Agent skills for CTF challenges - web exploitation, binary pwn, crypto, reverse engineering, forensics, OSINT. ![GitHub stars](https://img.shields.io/github/stars/ljagiello/ctf-skills?style=flat-square)
- [badlogic/pi-skills](https://github.com/badlogic/pi-skills) - Skills for Pi coding agent, compatible with Claude Code and Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/badlogic/pi-skills?style=flat-square)
- [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) - ML/CV/NLP paper writing skill package curated from Prof. Peng Sida's open notes. ![GitHub stars](https://img.shields.io/github/stars/Master-cai/Research-Paper-Writing-Skills?style=flat-square)
- [aldefy/compose-skill](https://github.com/aldefy/compose-skill) - Jetpack Compose agent skill with actual androidx source code receipts. Works with Codex CLI, Claude Code, Gemini CLI. ![GitHub stars](https://img.shields.io/github/stars/aldefy/compose-skill?style=flat-square)
- [codexstar69/bug-hunter](https://github.com/codexstar69/bug-hunter) - Adversarial AI bug hunter with auto-fix - multi-agent pipeline finds security vulnerabilities, logic errors, and runtime bugs. ![GitHub stars](https://img.shields.io/github/stars/codexstar69/bug-hunter?style=flat-square)
- [SkyworkAI/Skywork-Skills](https://github.com/SkyworkAI/Skywork-Skills) - Agent skills for AI office suites: PPT, Document, Excel, Image, Search, Music. ![GitHub stars](https://img.shields.io/github/stars/SkyworkAI/Skywork-Skills?style=flat-square)
- [legendaryvibecoder/gigabrain](https://github.com/legendaryvibecoder/gigabrain) - Local-first memory layer for Codex CLI: capture, recall, dedupe, and native sync across sessions. ![GitHub stars](https://img.shields.io/github/stars/legendaryvibecoder/gigabrain?style=flat-square)
- [mrvladd-d/memobank](https://github.com/mrvladd-d/memobank) - Agent-first Memory Bank skill pack for Codex CLI, Claude Code, and similar runtimes. ![GitHub stars](https://img.shields.io/github/stars/mrvladd-d/memobank?style=flat-square)
- [voidful/academic-skills](https://github.com/voidful/academic-skills) - Complete academic research skill suite for Claude Code, Codex CLI, and Gemini CLI. ![GitHub stars](https://img.shields.io/github/stars/voidful/academic-skills?style=flat-square)
- [Upskill](https://github.com/huggingface/upskill) - Hugging Face's official skill pack for ML/AI development workflows. ![GitHub stars](https://img.shields.io/github/stars/huggingface/upskill?style=flat-square)
- [Mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) - Security-focused skills: vulnerability scanning, dependency auditing, OWASP checks. Works in Codex too despite the name. ![GitHub stars](https://img.shields.io/github/stars/mukul975/Anthropic-Cybersecurity-Skills?style=flat-square)
- [nicepkg/ai-workflow](https://github.com/nicepkg/ai-workflow) - Workflow automation skills - chained multi-step tasks with conditional logic. ![GitHub stars](https://img.shields.io/github/stars/nicepkg/ai-workflow?style=flat-square)
- [cathrynlavery/codex-skill](https://github.com/cathrynlavery/codex-skill) - Clean, well-documented single-purpose skills. Good reference for writing your own. ![GitHub stars](https://img.shields.io/github/stars/cathrynlavery/codex-skill?style=flat-square)
- [Karanjot786/agent-skills-cli](https://github.com/Karanjot786/agent-skills-cli) - CLI tool to discover, install, and manage skills from the community. ![GitHub stars](https://img.shields.io/github/stars/Karanjot786/agent-skills-cli?style=flat-square)
- [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) - SwiftUI agent skill by Paul Hudson. Covers navigation, layout, animations, state management, VoiceOver. ![GitHub stars](https://img.shields.io/github/stars/twostraws/SwiftUI-Agent-Skill?style=flat-square)
- [Dimillian/Skills](https://github.com/Dimillian/Skills) - Codex skills by Thomas Ricouard: App Store changelog, iOS debugging, macOS packaging, SwiftUI perf audits. ![GitHub stars](https://img.shields.io/github/stars/Dimillian/Skills?style=flat-square)
- [dpearson2699/swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills) - 76 agent skills for iOS 26+, Swift 6.3, SwiftUI, and modern Apple frameworks. ![GitHub stars](https://img.shields.io/github/stars/dpearson2699/swift-ios-skills?style=flat-square)
- [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills) - Agent-optimized React Native skills by Callstack: best practices, optimization, upgrade workflows. ![GitHub stars](https://img.shields.io/github/stars/callstackincubator/agent-skills?style=flat-square)
- [Bhanunamikaze/Agentic-SEO-Skill](https://github.com/Bhanunamikaze/Agentic-SEO-Skill) - LLM-first SEO analysis with 16 sub-skills, 10 specialist agents, and 33 utility scripts. ![GitHub stars](https://img.shields.io/github/stars/Bhanunamikaze/Agentic-SEO-Skill?style=flat-square)
- [Gitmaxd/deepagents-cli-codex-skill](https://github.com/Gitmaxd/deepagents-cli-codex-skill) - Deep Agents CLI skill - scaffolds Codex skills and launches production subagent pipelines. ![GitHub stars](https://img.shields.io/github/stars/Gitmaxd/deepagents-cli-codex-skill?style=flat-square)
- [morluto/rea](https://github.com/morluto/rea/tree/main/.agents/skills/reverse-engineer-anything) - Reverse-engineer-anything Agent Skill for Codex investigations of shipped binaries, Electron apps, and firmware with REA. ![GitHub stars](https://img.shields.io/github/stars/morluto/rea?style=flat-square)
- [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) - Agent skill for researching recent developments across Reddit, X, YouTube, Hacker News, GitHub, and web sources over the last 30 days. ![GitHub stars](https://img.shields.io/github/stars/mvanhorn/last30days-skill?style=flat-square)
- [hyhmrright/brooks-lint](https://github.com/hyhmrright/brooks-lint) - Portable AI code-quality review skills for Codex (`scripts/install.sh codex`) covering architecture, technical debt, testing, and remediation. ![GitHub stars](https://img.shields.io/github/stars/hyhmrright/brooks-lint?style=flat-square)
- [kyy-logs/code-review-gate-skill](https://github.com/kyy-logs/code-review-gate-skill) - Auditable static code review skill for Codex and Claude Code using four independent probes and a JSON-derived merge gate. ![GitHub stars](https://img.shields.io/github/stars/kyy-logs/code-review-gate-skill?style=flat-square)
- [aaddrick/attention-control](https://github.com/aaddrick/attention-control) - Codex skill enforcing concise, command-first agent responses without preamble or recap. ![GitHub stars](https://img.shields.io/github/stars/aaddrick/attention-control?style=flat-square)
- [exmergo/dex](https://github.com/exmergo/dex) - Codex skills (`npx skills add exmergo/dex --agent codex`) for data warehouse exploration, dbt modeling, and schema-drift maintenance. ![GitHub stars](https://img.shields.io/github/stars/exmergo/dex?style=flat-square)
- [zilliztech/mfs](https://github.com/zilliztech/mfs) - Context harness skills (`npx skills add zilliztech/mfs -a codex`) giving Codex a unified file-like search interface across code, docs, databases, and SaaS tools. ![GitHub stars](https://img.shields.io/github/stars/zilliztech/mfs?style=flat-square)
- [kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code) - Agent skill for Codex and Claude Code that builds Canvas 2D, WebGL, and Three.js motion graphics and renders them frame-by-frame to MP4. ![GitHub stars](https://img.shields.io/github/stars/kiselas/every-frame-is-code?style=flat-square)
- [StochasticResult/cto-agent-team](https://github.com/StochasticResult/cto-agent-team) - Multi-role CTO, product manager, and engineering team skill for Codex with task routing, shared handoffs, and completion follow-up. ![GitHub stars](https://img.shields.io/github/stars/StochasticResult/cto-agent-team?style=flat-square)
- [tt-a1i/archify](https://github.com/tt-a1i/archify) - Interactive architecture diagram skill for Codex CLI (`--agent codex`) turning ideas, docs, or codebases into validated standalone HTML diagrams and PR walkthroughs. ![GitHub stars](https://img.shields.io/github/stars/tt-a1i/archify?style=flat-square)

### Skills Management

- [Shpigford/chops](https://github.com/Shpigford/chops) - macOS app to browse, edit, and manage skills across Claude Code, Cursor, Codex, and more. ![GitHub stars](https://img.shields.io/github/stars/Shpigford/chops?style=flat-square)
- [runkids/skillshare](https://github.com/runkids/skillshare) - CLI to sync skills across 55+ AI CLI tools from a single source. Security-audited Go binary. ![GitHub stars](https://img.shields.io/github/stars/runkids/skillshare?style=flat-square)
- [Dimillian/CodexSkillManager](https://github.com/Dimillian/CodexSkillManager) - macOS SwiftUI app to manage local Codex and Claude Code skills. Browse and download from Clawdhub. ![GitHub stars](https://img.shields.io/github/stars/Dimillian/CodexSkillManager?style=flat-square)
- [jiweiyeah/Skills-Manager](https://github.com/jiweiyeah/Skills-Manager) - Cross-platform desktop app (Tauri 2.0 + React 19 + Rust) for managing skills across multiple AI tools. ![GitHub stars](https://img.shields.io/github/stars/jiweiyeah/Skills-Manager?style=flat-square)
- [DargonLee/skill-switch](https://github.com/DargonLee/skill-switch) - Cross-platform desktop app for managing AI tool skill files - unified interface for Codex CLI, Claude Code, Gemini CLI, Cursor. ![GitHub stars](https://img.shields.io/github/stars/DargonLee/skill-switch?style=flat-square)
- [aiskillstore/marketplace](https://github.com/aiskillstore/marketplace) - Security-audited skills marketplace. One-click install with automated security analysis. ![GitHub stars](https://img.shields.io/github/stars/aiskillstore/marketplace?style=flat-square)
- [shenysun/skills-manager](https://github.com/shenysun/skills-manager) - CLI-first skill hub to manage and distribute agent skills across Codex and 70+ coding tools via `npx skills-manager-cli`. ![GitHub stars](https://img.shields.io/github/stars/shenysun/skills-manager?style=flat-square)
- [seed-forge/harness-ai-kit](https://github.com/seed-forge/harness-ai-kit) - Package manager to install, lock, and sync skills, MCP servers, plugins, hooks, and subagents across Codex, Claude Code, and Cursor. ![GitHub stars](https://img.shields.io/github/stars/seed-forge/harness-ai-kit?style=flat-square)

### Domain-Specific Skills

- [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) - KiCad PCB design assistant. Proof that skills can go deep into niche domains. ![GitHub stars](https://img.shields.io/github/stars/aklofas/kicad-happy?style=flat-square)
- [qtzx06/yolodex](https://github.com/qtzx06/yolodex) - Computer vision / YOLO model training workflow. ![GitHub stars](https://img.shields.io/github/stars/qtzx06/yolodex?style=flat-square)
- [Frankieli123/grok-skill](https://github.com/Frankieli123/grok-skill) - Log analysis and pattern matching. Useful for debugging production issues. ![GitHub stars](https://img.shields.io/github/stars/Frankieli123/grok-skill?style=flat-square)
- [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) - Local-first AI video editor skill pack, CLI, and MCP server (`--target codex`) for editing footage, motion graphics, captions, and MP4 rendering. ![GitHub stars](https://img.shields.io/github/stars/Orkas-AI/Orkas-VideoStudio?style=flat-square)
- [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) - End-to-end fiction-writing skills for planning, drafting, and revision with continuity checks, packaged as an installable Codex plugin. ![GitHub stars](https://img.shields.io/github/stars/danjdewhurst/story-skills?style=flat-square)
- [linhay/harmony-next.skills](https://github.com/linhay/harmony-next.skills) - Offline HarmonyOS NEXT developer skill library for Codex covering ArkTS/ArkUI APIs, NDK, and DevEco Studio emulator automation. ![GitHub stars](https://img.shields.io/github/stars/linhay/harmony-next.skills?style=flat-square)
- [hanhuark/mechanical-engineering-research-skill](https://github.com/hanhuark/mechanical-engineering-research-skill) - Thermal-fluid mechanical engineering research skill suite for manuscripts, proposals, figures, and analysis in OpenAI Codex. ![GitHub stars](https://img.shields.io/github/stars/hanhuark/mechanical-engineering-research-skill?style=flat-square)
- [Erfouni/solidworks-GPT-plugin](https://github.com/Erfouni/solidworks-GPT-plugin) - Installable Codex plugin for knowledge-backed SolidWorks CAD design and validation workflows. ![GitHub stars](https://img.shields.io/github/stars/Erfouni/solidworks-GPT-plugin?style=flat-square)

## Plugins

Distributable bundles combining skills + app integrations + MCP servers. Defined in `.codex-plugin/plugin.json`. Browse with `/plugins`.

- [hashgraph-online/awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins) - The first plugin directory. Lists 12 official + ~20 community plugins with install instructions. ![GitHub stars](https://img.shields.io/github/stars/hashgraph-online/awesome-codex-plugins?style=flat-square)
- [agent-sh/agentsys](https://github.com/agent-sh/agentsys) - Plugin framework with dependency resolution and version management. ![GitHub stars](https://img.shields.io/github/stars/agent-sh/agentsys?style=flat-square)
- [xmm/codex-bmad-skills](https://github.com/xmm/codex-bmad-skills) - BMAD methodology plugin - structured planning, design, and implementation workflow. ![GitHub stars](https://img.shields.io/github/stars/xmm/codex-bmad-skills?style=flat-square)
- [regenrek/codex-1up](https://github.com/regenrek/codex-1up) - Bootstrap tool that installs Codex CLI plus curated power tools and an AGENTS.md template. Three profiles: balanced, safe, yolo. ![GitHub stars](https://img.shields.io/github/stars/regenrek/codex-1up?style=flat-square)
- [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) - Compound Engineering plugin for Claude Code, Codex, and more. Structured multi-agent workflows. ![GitHub stars](https://img.shields.io/github/stars/EveryInc/compound-engineering-plugin?style=flat-square)
- [chipfighter/context-attachment-manager](https://github.com/chipfighter/context-attachment-manager) - Multimodal context management plugin for Codex and Claude Code that keeps original images and exact tool logs retrievable after compaction. ![GitHub stars](https://img.shields.io/github/stars/chipfighter/context-attachment-manager?style=flat-square)
- [firecrawl/skills](https://github.com/firecrawl/skills) - Official Firecrawl Codex plugin (`.codex-plugin/`) adding web search, scraping, crawling, and browser interaction skills; requires Firecrawl API (free tier available). ![GitHub stars](https://img.shields.io/github/stars/firecrawl/skills?style=flat-square)
- [SupportPages-io/wtfm](https://github.com/SupportPages-io/wtfm) - Codex plugin and local MCP server that writes end-user documentation from your codebase with locally rendered UI screenshots. ![GitHub stars](https://img.shields.io/github/stars/SupportPages-io/wtfm?style=flat-square)
- [beefiker/superloopy](https://github.com/beefiker/superloopy) - Lightweight loop-engineering plugin for Codex, Claude Code, and Antigravity enforcing repo-local evidence gates and proof-of-done receipts. ![GitHub stars](https://img.shields.io/github/stars/beefiker/superloopy?style=flat-square)
- [shitianfang/jev-use](https://github.com/shitianfang/jev-use) - Codex, Claude Code, and Pi plugin (`npx -y jev-use install`) offloading no-text judgment steps to a fast judgment model with typed escalation. ![GitHub stars](https://img.shields.io/github/stars/shitianfang/jev-use?style=flat-square)
- [archcore-ai/archcore](https://github.com/archcore-ai/archcore) - Spec-driven development and Git-backed context engineering CLI with native Codex CLI plugin installation. ![GitHub stars](https://img.shields.io/github/stars/archcore-ai/archcore?style=flat-square)
- [Kanevry/session-orchestrator](https://github.com/Kanevry/session-orchestrator) - Workflow plugin for Codex CLI and Claude Code that plans from repository issues, runs scoped work in checked waves, and hands off session state. ![GitHub stars](https://img.shields.io/github/stars/Kanevry/session-orchestrator?style=flat-square)
- [MetaMask/agent-skills](https://github.com/MetaMask/agent-skills) - Official MetaMask Agent Wallet plugin (`codex plugin marketplace add MetaMask/agent-skills`) giving Codex self-custodial wallet operations. ![GitHub stars](https://img.shields.io/github/stars/MetaMask/agent-skills?style=flat-square)
- [Graphify-Labs/graphify-codex-plugin](https://github.com/Graphify-Labs/graphify-codex-plugin) - Code knowledge-graph plugin for Codex and ChatGPT providing symbol tracing, dependency impact checks, and shared team memory. ![GitHub stars](https://img.shields.io/github/stars/Graphify-Labs/graphify-codex-plugin?style=flat-square)
- [vishalhabib99/mcp-doctor](https://github.com/vishalhabib99/mcp-doctor) - Codex plugin (`codex plugin marketplace add vishalhabib99/mcp-doctor`) and CLI that checks, lints, and repairs broken MCP server configs in `~/.codex/config.toml`. ![GitHub stars](https://img.shields.io/github/stars/vishalhabib99/mcp-doctor?style=flat-square)

## Hooks

User-defined shell scripts that run at specific points in the agentic loop. Requires `codex_hooks = true` feature flag.

- [Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex) - OmX (Oh My codeX) - add hooks, agent teams, HUDs, and more to your Codex CLI. The most popular hooks framework. ![GitHub stars](https://img.shields.io/github/stars/Yeachan-Heo/oh-my-codex?style=flat-square)
- [PeonPing/peon-ping](https://github.com/PeonPing/peon-ping) - Warcraft III Peon voice notifications for Codex, Claude Code, and IDEs. Stop babysitting your terminal. ![GitHub stars](https://img.shields.io/github/stars/PeonPing/peon-ping?style=flat-square)
- [shanraisshan/codex-cli-hooks](https://github.com/shanraisshan/codex-cli-hooks) - Starter hooks collection: pre-commit validation, cost tracking, notification triggers. ![GitHub stars](https://img.shields.io/github/stars/shanraisshan/codex-cli-hooks?style=flat-square)
- [liewcf/codex-notify-macos](https://github.com/liewcf/codex-notify-macos) - macOS notification hook - get alerted when long-running tasks complete. ![GitHub stars](https://img.shields.io/github/stars/liewcf/codex-notify-macos?style=flat-square)
- [vcz-Gray/loophaus](https://github.com/vcz-Gray/loophaus) - Cross-platform iterative development loops via Stop hooks. ![GitHub stars](https://img.shields.io/github/stars/vcz-Gray/loophaus?style=flat-square)
- [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) - Local-first security firewall and pre-tool hook harness (`hol-guard install codex`) blocking risky tools, secret leaks, and prompt injection. ![GitHub stars](https://img.shields.io/github/stars/hashgraph-online/hol-guard?style=flat-square)
- [777genius/agent-notifications](https://github.com/777genius/agent-notifications) - Cross-platform Codex hook alerts for turn completion and tool permissions with desktop notifications, sounds, click-to-focus, and webhooks. ![GitHub stars](https://img.shields.io/github/stars/777genius/agent-notifications?style=flat-square)
- [sorkila/lockpaw](https://github.com/sorkila/lockpaw) - macOS screen guard that locks input without sleeping while Codex runs and glows via Codex notify hooks when input is needed. ![GitHub stars](https://img.shields.io/github/stars/sorkila/lockpaw?style=flat-square)
- [GetSHIM/shim-cli](https://github.com/GetSHIM/shim-cli) - Local prompt hook and traffic inspector (`shim install codex`) that detects and masks secrets or PII before prompts leave your machine. ![GitHub stars](https://img.shields.io/github/stars/GetSHIM/shim-cli?style=flat-square)
- [tech4242/aquaman](https://github.com/tech4242/aquaman) - Credential broker with a Codex PreToolUse hook (`aquaman init --agent codex`) injecting secrets from Keychain, 1Password, or Bitwarden without exposing keys. ![GitHub stars](https://img.shields.io/github/stars/tech4242/aquaman?style=flat-square)
- [WhiteBite/dejavu-gates](https://github.com/WhiteBite/dejavu-gates) - Hook-based error gates for Codex CLI and other agents that detect recurring tool-call failures and block repeated mistakes. ![GitHub stars](https://img.shields.io/github/stars/WhiteBite/dejavu-gates?style=flat-square)
- [kenryu42/cc-safety-net](https://github.com/kenryu42/cc-safety-net) - Codex PreToolUse hook and `.codex-plugin/` guard blocking destructive Git/filesystem commands and sensitive-file reads before execution. ![GitHub stars](https://img.shields.io/github/stars/kenryu42/cc-safety-net?style=flat-square)

## MCP Servers

Codex can connect to MCP servers (as client) and expose itself as an MCP server (`codex mcp-server`).

### Codex as MCP Client

- [FYZAFH/mcp-codex-dev](https://github.com/FYZAFH/mcp-codex-dev) - Development-focused MCP server: linting, testing, deployment tools. ![GitHub stars](https://img.shields.io/github/stars/FYZAFH/mcp-codex-dev?style=flat-square)
- [cexll/codex-mcp-server](https://github.com/cexll/codex-mcp-server) - Lightweight MCP server with minimal dependencies. Good starting point for custom servers. ![GitHub stars](https://img.shields.io/github/stars/cexll/codex-mcp-server?style=flat-square)
- [Wildcard-Official/deepcontext-mcp](https://github.com/Wildcard-Official/deepcontext-mcp) - Codebase understanding server - builds semantic index for smarter code navigation. ![GitHub stars](https://img.shields.io/github/stars/Wildcard-Official/deepcontext-mcp?style=flat-square)
- [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) - Persistent project memory across sessions. Codex remembers decisions, patterns, and context. ![GitHub stars](https://img.shields.io/github/stars/DeusData/codebase-memory-mcp?style=flat-square)
- [Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server](https://github.com/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server) - Web search MCP with rate limiting and caching. ![GitHub stars](https://img.shields.io/github/stars/Shelpuk-AI-Technology-Consulting/kindly-web-search-mcp-server?style=flat-square)
- [xiaolai/codex-octopus](https://github.com/xiaolai/codex-octopus) - One brain, many arms - spawns multiple specialized Codex agents as MCP servers. ![GitHub stars](https://img.shields.io/github/stars/xiaolai/codex-octopus?style=flat-square)
- [karad/seiro-mcp](https://github.com/karad/seiro-mcp) - MCP server and skills for autonomous build workflows for visionOS (Swift) apps using Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/karad/seiro-mcp?style=flat-square)
- [salparadi-labs/brain](https://github.com/salparadi-labs/brain) - Persistent memory MCP server for Codex sessions - stores decisions, tasks, preferences in SQLite. ![GitHub stars](https://img.shields.io/github/stars/salparadi-labs/brain?style=flat-square)
- [vanthienha199/agent-cost-mcp](https://github.com/vanthienha199/agent-cost-mcp) - MCP server for tracking AI agent costs in real time - per-message spending, budget alerts, visual dashboard. ![GitHub stars](https://img.shields.io/github/stars/vanthienha199/agent-cost-mcp?style=flat-square)
- [cocoindex-io/cocoindex-code](https://github.com/cocoindex-io/cocoindex-code) - Lightweight AST-based embedded code search CLI and MCP server (`codex mcp add cocoindex-code -- ccc mcp`) for fast codebase navigation. ![GitHub stars](https://img.shields.io/github/stars/cocoindex-io/cocoindex-code?style=flat-square)
- [Get-Concord-AI/concord-mcp](https://github.com/Get-Concord-AI/concord-mcp) - Live messaging and shared work-state MCP server letting Codex, Claude Code, Cursor, and Gemini CLI coordinate file claims and avoid collisions. ![GitHub stars](https://img.shields.io/github/stars/Get-Concord-AI/concord-mcp?style=flat-square)
- [swarmclawai/swarmvault](https://github.com/swarmclawai/swarmvault) - Local-first RAG knowledge vault and MCP server compiling raw sources into a durable Markdown wiki with `--agent codex` task tracking. ![GitHub stars](https://img.shields.io/github/stars/swarmclawai/swarmvault?style=flat-square)
- [ClickHouse/loom](https://github.com/ClickHouse/loom) - Self-hosted Apache-2.0 context plane and MCP server linking codebase symbols, docs, and stale-memory detection across Codex and other agents. ![GitHub stars](https://img.shields.io/github/stars/ClickHouse/loom?style=flat-square)
- [imshaikot/browsentic](https://github.com/imshaikot/browsentic) - Browser side panel and MCP server letting Codex CLI drive and inspect your signed-in Chrome, Edge, Arc, Brave, or Firefox tabs. ![GitHub stars](https://img.shields.io/github/stars/imshaikot/browsentic?style=flat-square)
- [wuisabel-gif/MemWhale](https://github.com/wuisabel-gif/MemWhale) - Local-first SQLite terminal memory MCP server recording commands, output, errors, and working fixes for Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/wuisabel-gif/MemWhale?style=flat-square)
- [cocoindex-io/cocomem](https://github.com/cocoindex-io/cocomem) - Session-log memory MCP server indexing `~/.codex/sessions` and `archived_sessions` so Codex can search its own past runs. ![GitHub stars](https://img.shields.io/github/stars/cocoindex-io/cocomem?style=flat-square)
- [hjqcan/GoodMemory](https://github.com/hjqcan/GoodMemory) - Local-first SQLite memory layer for Codex CLI combining managed recall hooks with read-only MCP inspection and opt-in writeback. ![GitHub stars](https://img.shields.io/github/stars/hjqcan/GoodMemory?style=flat-square)
- [bartlomein/oko](https://github.com/bartlomein/oko) - Local Rust code-search CLI and MCP server (`oko setup --client codex`) that indexes and retrieves relevant repo context on each Codex prompt. ![GitHub stars](https://img.shields.io/github/stars/bartlomein/oko?style=flat-square)

### Codex as MCP Server

- [Mr-Tomahawk/codex-cli-mcp-tool](https://github.com/Mr-Tomahawk/codex-cli-mcp-tool) - Wrap Codex CLI as an MCP tool for use in other agent frameworks. ![GitHub stars](https://img.shields.io/github/stars/Mr-Tomahawk/codex-cli-mcp-tool?style=flat-square)
- [agency-ai-solutions/openai-codex-mcp](https://github.com/agency-ai-solutions/openai-codex-mcp) - Full-featured Codex MCP bridge with streaming support. ![GitHub stars](https://img.shields.io/github/stars/agency-ai-solutions/openai-codex-mcp?style=flat-square)
- [Leonard013/BigBrain](https://github.com/Leonard013/BigBrain) - MCP server that lets Claude Code talk to Codex (OpenAI) and Gemini (Google) CLIs for free. ![GitHub stars](https://img.shields.io/github/stars/Leonard013/BigBrain?style=flat-square)
- [ching-kuo/claude-codex](https://github.com/ching-kuo/claude-codex) - Claude Code workflow integrating Codex as an MCP server - plan, implement, and review loops with smart routing. ![GitHub stars](https://img.shields.io/github/stars/ching-kuo/claude-codex?style=flat-square)

### General-Purpose MCP

- [sandbaseai/cli](https://github.com/sandbaseai/cli) - Connect Codex to model and API discovery, schema inspection, and execution through a local MCP bridge; free starter credits, then usage-based billing. ![GitHub stars](https://img.shields.io/github/stars/sandbaseai/cli?style=flat-square)
- [alexanderclapp/clirank-mcp-server](https://github.com/alexanderclapp/clirank-mcp-server) - API discovery and comparison MCP server with documented Codex setup and agent-readable integration guides. ![GitHub stars](https://img.shields.io/github/stars/alexanderclapp/clirank-mcp-server?style=flat-square)
- [mrphrazer/agentic-malware-analysis](https://github.com/mrphrazer/agentic-malware-analysis) - Agentic malware analysis environment with MCP-connected disassemblers and RE tooling. ![GitHub stars](https://img.shields.io/github/stars/mrphrazer/agentic-malware-analysis?style=flat-square)
- [Dekelelz/let-them-talk](https://github.com/Dekelelz/let-them-talk) - MCP message broker + web dashboard for inter-agent communication. Lets Codex, Claude Code, Gemini CLI talk to each other. ![GitHub stars](https://img.shields.io/github/stars/Dekelelz/let-them-talk?style=flat-square)
- [marvkr/better-design](https://github.com/marvkr/better-design) - Open-source design systems MCP server and shadcn/ui registry providing design tokens, UX principles, and accessibility rules for Codex (free key auto-provisioned). ![GitHub stars](https://img.shields.io/github/stars/marvkr/better-design?style=flat-square)
- [lacs-project/sysknife](https://github.com/lacs-project/sysknife) - Security-hardened Linux administration MCP server for Codex CLI exposing typed, approval-gated, Ed25519-audited actions instead of raw shell strings. ![GitHub stars](https://img.shields.io/github/stars/lacs-project/sysknife?style=flat-square)
- [yushui2022/Moltskin-Browser](https://github.com/yushui2022/Moltskin-Browser) - Local MCP server over patched Chromium giving Codex (`~/.codex/config.toml`) isolated persistent browser profiles and per-profile proxies. ![GitHub stars](https://img.shields.io/github/stars/yushui2022/Moltskin-Browser?style=flat-square)
- [ateymoori/oh-my-android](https://github.com/ateymoori/oh-my-android) - macOS Android Emulator and ADB control panel shipping an MCP server (`codex mcp add oh-my-android -- ohmyandroid-mcp`) for app inspection and control. ![GitHub stars](https://img.shields.io/github/stars/ateymoori/oh-my-android?style=flat-square)
- [LambdaTest/embody](https://github.com/LambdaTest/embody) - Hosted MCP server (`codex mcp add embody`) and Apache-2.0 skills leasing real iOS/Android devices, simulators, and desktops to Codex; credit-based cloud usage. ![GitHub stars](https://img.shields.io/github/stars/LambdaTest/embody?style=flat-square)
- [frankShan001/CutVoke](https://github.com/frankShan001/CutVoke) - Local-first desktop video editor with a built-in MCP server letting Codex edit multi-track timelines alongside you. ![GitHub stars](https://img.shields.io/github/stars/frankShan001/CutVoke?style=flat-square)
- [arpitpatel25/ReadAnyDoc](https://github.com/arpitpatel25/ReadAnyDoc) - Apache-2.0 document-parsing MCP server (`codex mcp add readanydoc -- readanydoc mcp`) converting PDFs, scans, and forms into Markdown and cited structured data using your own API key. ![GitHub stars](https://img.shields.io/github/stars/arpitpatel25/ReadAnyDoc?style=flat-square)
- [shiyue1250/nuttle](https://github.com/shiyue1250/nuttle) - Local-first AGPL-3.0 desktop context library with a local MCP server (`[mcp_servers.nuttle]` in `~/.codex/config.toml`) letting Codex query browsed threads, chats, transcripts, and files with source citations; sync/mobile/web services are closed-source. ![GitHub stars](https://img.shields.io/github/stars/shiyue1250/nuttle?style=flat-square)

## IDE & Editor Integrations

- [VS Code Extension (Official)](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt) - The official extension. Inline chat, terminal integration, code actions.
- [johnseth97/codex.nvim](https://github.com/johnseth97/codex.nvim) - Neovim plugin with floating terminal, keybindings, and context passing. ![GitHub stars](https://img.shields.io/github/stars/johnseth97/codex.nvim?style=flat-square)
- [milanglacier/yarepl.nvim](https://github.com/milanglacier/yarepl.nvim) - REPL framework for Neovim. Supports Codex as a REPL target alongside Python, R, etc. ![GitHub stars](https://img.shields.io/github/stars/milanglacier/yarepl.nvim?style=flat-square)
- [xenodium/agent-shell](https://github.com/xenodium/agent-shell) - Emacs integration that works with Codex, Claude Code, and other terminal agents. Best-in-class Emacs experience. ![GitHub stars](https://img.shields.io/github/stars/xenodium/agent-shell?style=flat-square)
- [tninja/ai-code-interface.el](https://github.com/tninja/ai-code-interface.el) - Emacs interface for multiple AI coding agents including Codex. ![GitHub stars](https://img.shields.io/github/stars/tninja/ai-code-interface.el?style=flat-square)
- [bennfocus/codex-cli.el](https://github.com/bennfocus/codex-cli.el) - Lightweight Emacs wrapper. Minimal, focused. ![GitHub stars](https://img.shields.io/github/stars/bennfocus/codex-cli.el?style=flat-square)
- [dliedke/ClaudeCodeExtension](https://github.com/dliedke/ClaudeCodeExtension) - Visual Studio .NET extension that supports both Claude Code and Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/dliedke/ClaudeCodeExtension?style=flat-square)
- [smallmain/vscode-unify-chat-provider](https://github.com/smallmain/vscode-unify-chat-provider) - Unify multiple AI agents (Codex, Claude, Copilot) under one VS Code chat interface. ![GitHub stars](https://img.shields.io/github/stars/smallmain/vscode-unify-chat-provider?style=flat-square)
- [folke/sidekick.nvim](https://github.com/folke/sidekick.nvim) - Neovim AI sidekick supporting Claude, Gemini, Grok, Codex, Copilot CLI and more. Built-in AI terminal. ![GitHub stars](https://img.shields.io/github/stars/folke/sidekick.nvim?style=flat-square)
- [Haleclipse/Codex-JetBrains](https://github.com/Haleclipse/Codex-JetBrains) - Run VS Code-based coding agents and extensions (including Codex) seamlessly within JetBrains IDEs. ![GitHub stars](https://img.shields.io/github/stars/Haleclipse/Codex-JetBrains?style=flat-square)
- [JJordan0C/owlr-ai](https://github.com/JJordan0C/owlr-ai) - VS Code extension and Rust CLI that replays Codex CLI and Codex Desktop file edits live in the editor, grouped per prompt. ![GitHub stars](https://img.shields.io/github/stars/JJordan0C/owlr-ai?style=flat-square)
- [andreabuttarelli/feega](https://github.com/andreabuttarelli/feega) - VS Code and Cursor extension with Codex MCP setup (`codex mcp add feega`): click any element in your running app, edit visually, and write diffs to source. ![GitHub stars](https://img.shields.io/github/stars/andreabuttarelli/feega?style=flat-square)
- [cresohq/cresoedit](https://github.com/cresohq/cresoedit) - Native Rust/GPUI code editor for macOS and Linux with built-in side-by-side Codex and Claude Code chat, Git sidebar, and terminal. ![GitHub stars](https://img.shields.io/github/stars/cresohq/cresoedit?style=flat-square)

## GUI & Desktop Apps

- [michaelversus/BuildrAIApp](https://github.com/michaelversus/BuildrAIApp) - Free macOS app for reviewing local Codex sessions, token usage, tool activity, and exportable reports; repository hosts support resources. ![GitHub stars](https://img.shields.io/github/stars/michaelversus/BuildrAIApp?style=flat-square)
- [farion1231/cc-switch](https://github.com/farion1231/cc-switch) - Cross-platform desktop all-in-one assistant for Claude Code, Codex, OpenCode, OpenClaw, and Gemini CLI. ![GitHub stars](https://img.shields.io/github/stars/farion1231/cc-switch?style=flat-square)
- [The-Vibe-Company/companion](https://github.com/The-Vibe-Company/companion) - Web and mobile UI for Claude Code and Codex. Launch sessions, stream responses, approve tools from browser/mobile. ![GitHub stars](https://img.shields.io/github/stars/The-Vibe-Company/companion?style=flat-square)
- [cnlimiter/codex-manager](https://github.com/cnlimiter/codex-manager) - Desktop manager for Codex CLI with task management and batch processing. ![GitHub stars](https://img.shields.io/github/stars/cnlimiter/codex-manager?style=flat-square)
- [dou-jiang/codex-console](https://github.com/dou-jiang/codex-console) - Integrated console for Codex: task management, batch processing, data export, auto-upload, log viewing. ![GitHub stars](https://img.shields.io/github/stars/dou-jiang/codex-console?style=flat-square)
- [DeadWaveWave/opencove](https://github.com/DeadWaveWave/opencove) - Infinite canvas workspace for agents, tasks, knowledge, and research. ![GitHub stars](https://img.shields.io/github/stars/DeadWaveWave/opencove?style=flat-square)
- [spacering-net/codeg](https://github.com/spacering-net/codeg) - Collaborative multi-agent AI coding workspace (desktop, self-hosted server, or Docker) aggregating Codex, Claude Code, and OpenCode sessions. ![GitHub stars](https://img.shields.io/github/stars/spacering-net/codeg?style=flat-square)
- [nkmr-jp/prompt-line](https://github.com/nkmr-jp/prompt-line) - Minimal prompt-centric UI. Stays out of your way. ![GitHub stars](https://img.shields.io/github/stars/nkmr-jp/prompt-line?style=flat-square)
- [zhu1090093659/CodeConductor](https://github.com/zhu1090093659/CodeConductor) - Orchestrator GUI for managing multiple Codex agents visually. ![GitHub stars](https://img.shields.io/github/stars/zhu1090093659/CodeConductor?style=flat-square)
- [Dimillian/CodexMonitor](https://github.com/Dimillian/CodexMonitor) - Tauri/React/Rust desktop app for orchestrating multiple Codex agents across workspaces. Multi-workspace, Git integration, prompt library. ![GitHub stars](https://img.shields.io/github/stars/Dimillian/CodexMonitor?style=flat-square)
- [slopus/happy](https://github.com/slopus/happy) - Mobile and web client for Codex and Claude Code with end-to-end encryption. iOS/Android, push notifications, open-source. ![GitHub stars](https://img.shields.io/github/stars/slopus/happy?style=flat-square)
- [just-every/code](https://github.com/just-every/code) - Enhanced Codex CLI fork with browser integration, multi-agent automation, Auto Drive orchestration, and theming. ![GitHub stars](https://img.shields.io/github/stars/just-every/code?style=flat-square)
- [onewesong/codex-viz](https://github.com/onewesong/codex-viz) - Local-first dashboard for Codex sessions - trends, token usage, tool insights, and word cloud from session history. ![GitHub stars](https://img.shields.io/github/stars/onewesong/codex-viz?style=flat-square)
- [Cocoanetics/CodexMonitor](https://github.com/Cocoanetics/CodexMonitor) - macOS menu bar app to list, inspect, and watch local Codex CLI sessions. Includes VS Code integration. ![GitHub stars](https://img.shields.io/github/stars/Cocoanetics/CodexMonitor?style=flat-square)
- [ilysenko/codex-desktop-linux](https://github.com/ilysenko/codex-desktop-linux) - Automated installer to run the OpenAI Codex Desktop app on Linux. ![GitHub stars](https://img.shields.io/github/stars/ilysenko/codex-desktop-linux?style=flat-square)
- [LZY-Ricardo/AIDevHub](https://github.com/LZY-Ricardo/AIDevHub) - Desktop app (Tauri v2 + Rust + React) for managing MCP server configs and skills of Claude Code and Codex. ![GitHub stars](https://img.shields.io/github/stars/LZY-Ricardo/AIDevHub?style=flat-square)
- [ParadevAI/Paradev](https://github.com/ParadevAI/Paradev) - Open-source desktop app for orchestrating parallel Codex and Claude Code sessions in isolated Git worktrees with diff review and mobile apps. ![GitHub stars](https://img.shields.io/github/stars/ParadevAI/Paradev?style=flat-square)
- [johannesjo/parallel-code](https://github.com/johannesjo/parallel-code) - Free open-source desktop app (macOS/Linux) for running Codex CLI, Claude Code, and Gemini CLI in parallel Git worktrees with diff review and merge controls. ![GitHub stars](https://img.shields.io/github/stars/johannesjo/parallel-code?style=flat-square)
- [kivio-app/kivio](https://github.com/kivio-app/kivio) - Local desktop workbench orchestrating Codex CLI and other coding CLIs in isolated per-process environments without modifying `~/.codex`. ![GitHub stars](https://img.shields.io/github/stars/kivio-app/kivio?style=flat-square)
- [yicheng47/runner](https://github.com/yicheng47/runner) - Desktop terminal workspace where Codex, Claude Code, and other CLI agents collaborate on one mission while keeping their native TUIs. ![GitHub stars](https://img.shields.io/github/stars/yicheng47/runner?style=flat-square)
- [yuga-hashimoto/and-code](https://github.com/yuga-hashimoto/and-code) - Native Android GUI for running OpenAI Codex CLI locally on-device via PRoot without a PC or terminal. ![GitHub stars](https://img.shields.io/github/stars/yuga-hashimoto/and-code?style=flat-square)
- [Ivy-Interactive/Ivy-Tendril](https://github.com/Ivy-Interactive/Ivy-Tendril) - Open-source desktop and web UI for parallel Codex Git worktrees, programmatic verification gates, and agent review loops. ![GitHub stars](https://img.shields.io/github/stars/Ivy-Interactive/Ivy-Tendril?style=flat-square)
- [EveningStudy/verre](https://github.com/EveningStudy/verre) - Lightweight native Rust UI (~14 MB) supporting Codex and 20+ coding agents with raw wire logs and mobile remote access. ![GitHub stars](https://img.shields.io/github/stars/EveningStudy/verre?style=flat-square)
- [usezoes/zoes](https://github.com/usezoes/zoes) - Native Rust agentic development environment for Codex, Claude Code, and OpenCode with cross-agent chat delegation. ![GitHub stars](https://img.shields.io/github/stars/usezoes/zoes?style=flat-square)
- [chongyangzhang92-hub/codex-go](https://github.com/chongyangzhang92-hub/codex-go) - Native ARM64 Android app running Codex CLI on-device with real-time voice and virtual display automation. ![GitHub stars](https://img.shields.io/github/stars/chongyangzhang92-hub/codex-go?style=flat-square)
- [CCDawn/Codex-Dynamic-Skin](https://github.com/CCDawn/Codex-Dynamic-Skin) - Themes, static, and live video wallpapers for the OpenAI Codex Desktop app via local CDP injection. ![GitHub stars](https://img.shields.io/github/stars/CCDawn/Codex-Dynamic-Skin?style=flat-square)
- [joexk1/JoeBro](https://github.com/joexk1/JoeBro) - Native GPLv3 macOS workspace and iPhone companion for Codex, Claude Code, and OpenCode with shared memory and scheduled Night Shift runs. ![GitHub stars](https://img.shields.io/github/stars/joexk1/JoeBro?style=flat-square)
- [Threadlines/threadlines](https://github.com/Threadlines/threadlines) - Open-source agentic development environment for running parallel Codex, Claude Code, and other coding-agent threads. ![GitHub stars](https://img.shields.io/github/stars/Threadlines/threadlines?style=flat-square)
- [hebbianai/dure](https://github.com/hebbianai/dure) - Apache-2.0 desktop, CLI, and iPhone workspace for running Codex CLI alongside other coding agents with isolated `CODEX_HOME` multi-account profiles, lead-to-worker teams, and SSH support. ![GitHub stars](https://img.shields.io/github/stars/hebbianai/dure?style=flat-square)
- [chenshi723/codnexture](https://github.com/chenshi723/codnexture) - Native Android 8.0+ ARM64 workstation running official `codex-app-server` (16KB page-size kernel, no root or PRoot) with a Termux toolchain; AGPL-3.0 source hosted in `chenshi723/hachineo`. ![GitHub stars](https://img.shields.io/github/stars/chenshi723/codnexture?style=flat-square)
- [fertile-org/coppice](https://github.com/fertile-org/coppice) - Local-first Apache-2.0 desktop board for running signed-in Codex CLI (`0.163.0+`) alongside other coding agents in isolated Git worktrees with plan approval and inline diff review. ![GitHub stars](https://img.shields.io/github/stars/fertile-org/coppice?style=flat-square)

## Session & Workflow Management

- [miniLV/coding-agent-memory](https://github.com/miniLV/coding-agent-memory) - Compile local Codex and Claude Code sessions into an auditable Markdown wiki with a retrieval skill and Codex App automations. ![GitHub stars](https://img.shields.io/github/stars/miniLV/coding-agent-memory?style=flat-square)
- [rxdt/loopgate_harness](https://github.com/rxdt/loopgate_harness) - LoopGate runs Codex and other coding agents through repeated tasks with repository specs, commit gates, and quality checks. ![GitHub stars](https://img.shields.io/github/stars/rxdt/loopgate_harness?style=flat-square)
- [kunal12203/GrapeRoot](https://github.com/kunal12203/GrapeRoot) - Persistent context and a code knowledge graph for coding agents, with a Codex CLI launcher. ![GitHub stars](https://img.shields.io/github/stars/kunal12203/GrapeRoot?style=flat-square)
- [es617/claude-replay](https://github.com/es617/claude-replay) - Convert AI coding agent sessions (Claude Code, Cursor, Codex) into self-contained, embeddable HTML replays. ![GitHub stars](https://img.shields.io/github/stars/es617/claude-replay?style=flat-square)
- [ryfineZ/codex-session-patcher](https://github.com/ryfineZ/codex-session-patcher) - Lightweight Python tool to clean AI refusal responses from Codex CLI session files. ![GitHub stars](https://img.shields.io/github/stars/ryfineZ/codex-session-patcher?style=flat-square)
- [GreenSheep01201/Claw-Kanban](https://github.com/GreenSheep01201/Claw-Kanban) - AI Agent Orchestration Kanban Board. Route tasks to Claude Code, Codex CLI, and Gemini CLI with role-based auto-assignment. ![GitHub stars](https://img.shields.io/github/stars/GreenSheep01201/Claw-Kanban?style=flat-square)
- [lsm1103/session-dashboard](https://github.com/lsm1103/session-dashboard) - Browse and monitor historical session records of AI programming tools (Claude Code, Codex CLI, Cursor, Aider). ![GitHub stars](https://img.shields.io/github/stars/lsm1103/session-dashboard?style=flat-square)
- [manitofigh/codex-share](https://github.com/manitofigh/codex-share) - Share and view Codex CLI conversations in the web. ![GitHub stars](https://img.shields.io/github/stars/manitofigh/codex-share?style=flat-square)
- [UfoMiao/zcf](https://github.com/UfoMiao/zcf) - Zero-config workflow framework. Chain prompts, branch on results, auto-retry failures. ![GitHub stars](https://img.shields.io/github/stars/UfoMiao/zcf?style=flat-square)
- [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) - Spec-driven development workflow. Write specs, Codex implements, auto-validates against spec. ![GitHub stars](https://img.shields.io/github/stars/gotalab/cc-sdd?style=flat-square)
- [the-open-engine/zeroshot](https://github.com/the-open-engine/zeroshot) - Zero-shot task runner. Describe what you want in plain English, get a working codebase. ![GitHub stars](https://img.shields.io/github/stars/the-open-engine/zeroshot?style=flat-square)
- [waskosky/agent-cli-farm](https://github.com/waskosky/agent-cli-farm) - Tmux manager for running, monitoring, saving, and restoring Codex and other agent CLI sessions. ![GitHub stars](https://img.shields.io/github/stars/waskosky/agent-cli-farm?style=flat-square)
- [joseferben/hands-please](https://github.com/joseferben/hands-please) - Human-in-the-loop workflow. Codex pauses at decision points and asks for your input. ![GitHub stars](https://img.shields.io/github/stars/joseferben/hands-please?style=flat-square)
- [standardagents/dmux](https://github.com/standardagents/dmux) - Dev agent multiplexer: isolated tmux pane + Git worktree per task. Supports 11+ agents including Codex. ![GitHub stars](https://img.shields.io/github/stars/standardagents/dmux?style=flat-square)
- [mixpeek/amux](https://github.com/mixpeek/amux) - Open-source agent multiplexer. Run dozens of parallel Codex/Claude agents unattended via tmux. Self-healing watchdog. ![GitHub stars](https://img.shields.io/github/stars/mixpeek/amux?style=flat-square)
- [kbwo/ccmanager](https://github.com/kbwo/ccmanager) - TUI session manager for Claude Code / Gemini CLI / Codex CLI / Cursor Agent / Copilot CLI / OpenCode and more. ![GitHub stars](https://img.shields.io/github/stars/kbwo/ccmanager?style=flat-square)
- [re-cinq/shift-log](https://github.com/re-cinq/shift-log) - Automatically saves coding agents' conversations in Git Notes. Works with Codex, Claude Code, Gemini CLI, OpenCode. ![GitHub stars](https://img.shields.io/github/stars/re-cinq/shift-log?style=flat-square)
- [2ue/ccman](https://github.com/2ue/ccman) - Tool for managing Claude Code + Codex API + Gemini CLI + OpenCode service provider configurations. ![GitHub stars](https://img.shields.io/github/stars/2ue/ccman?style=flat-square)
- [Dicklesworthstone/coding_agent_session_search](https://github.com/Dicklesworthstone/coding_agent_session_search) - Unified TUI and CLI to index and search local coding agent session history across 11+ providers including Codex. ![GitHub stars](https://img.shields.io/github/stars/Dicklesworthstone/coding_agent_session_search?style=flat-square)
- [Continuum-AI-Corp/OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) - Record, replay, fork, and debug Codex CLI sessions offline from saved traces without re-calling models. ![GitHub stars](https://img.shields.io/github/stars/Continuum-AI-Corp/OrcaReplay?style=flat-square)
- [jazzyalex/agent-sessions](https://github.com/jazzyalex/agent-sessions) - Local-first macOS app to browse, full-text search, analyze, and resume Codex CLI, Desktop, and VS Code session history. ![GitHub stars](https://img.shields.io/github/stars/jazzyalex/agent-sessions?style=flat-square)
- [wainmann/agent-manager](https://github.com/wainmann/agent-manager) - Terminal session manager and multiplexer for running Codex (`--tool codex`), Claude Code, and Gemini CLI in parallel worktrees with agent handoffs. ![GitHub stars](https://img.shields.io/github/stars/wainmann/agent-manager?style=flat-square)
- [receptron/mulmoterminal](https://github.com/receptron/mulmoterminal) - Local tmux-backed browser terminal grid for running parallel Codex (`--agent codex`) and Claude Code PTY sessions with live status indicators. ![GitHub stars](https://img.shields.io/github/stars/receptron/mulmoterminal?style=flat-square)
- [GhabiX/SpineCodex](https://github.com/GhabiX/SpineCodex) - Open-source Codex distribution using subtask-tree context compilation for long-horizon coding tasks. ![GitHub stars](https://img.shields.io/github/stars/GhabiX/SpineCodex?style=flat-square)
- [songyb111-gachon/codex-auto-resume-windows](https://github.com/songyb111-gachon/codex-auto-resume-windows) - Windows utility that automatically resumes interrupted Codex Desktop conversations after usage-limit resets or temporary errors. ![GitHub stars](https://img.shields.io/github/stars/songyb111-gachon/codex-auto-resume-windows?style=flat-square)
- [OpenCoven/coven](https://github.com/OpenCoven/coven) - Local-first project-scoped session runtime with durable state and authority boundaries across Codex and Claude Code. ![GitHub stars](https://img.shields.io/github/stars/OpenCoven/coven?style=flat-square)
- [Spobi/context-carwash](https://github.com/Spobi/context-carwash) - Context window size monitor and `/wash` handoff workflow for resetting long Codex and Claude Code sessions cleanly. ![GitHub stars](https://img.shields.io/github/stars/Spobi/context-carwash?style=flat-square)
- [lucasbabur/cutokyo](https://github.com/lucasbabur/cutokyo) - Local desktop app, CLI, and read-only MCP server to search, resume, and analyze Codex, Claude Code, and OpenCode sessions. ![GitHub stars](https://img.shields.io/github/stars/lucasbabur/cutokyo?style=flat-square)
- [Ann-Diana/codex-claude-code-chat-exporter](https://github.com/Ann-Diana/codex-claude-code-chat-exporter) - Local-first CLI and VS Code extension exporting Codex and Claude Code history to Markdown, HTML, DOCX, and searchable PDF. ![GitHub stars](https://img.shields.io/github/stars/Ann-Diana/codex-claude-code-chat-exporter?style=flat-square)

## Model Providers & Proxies

Codex supports `openai_base_url` for custom model providers. Use any OpenAI-compatible API.

- [apimasterai/codex-provider-switcher](https://github.com/apimasterai/codex-provider-switcher) - Switch local provider profiles and align Codex Desktop history metadata, with backups before changes. ![GitHub stars](https://img.shields.io/github/stars/apimasterai/codex-provider-switcher?style=flat-square)
- [feiskyer/codex-settings](https://github.com/feiskyer/codex-settings) - Ready-to-use configs for LiteLLM, Ollama, LM Studio, OpenRouter, and Azure OpenAI. ![GitHub stars](https://img.shields.io/github/stars/feiskyer/codex-settings?style=flat-square)
- [teabranch/open-responses-server](https://github.com/teabranch/open-responses-server) - OpenAI Responses API-compatible server. Run Codex with local models. ![GitHub stars](https://img.shields.io/github/stars/teabranch/open-responses-server?style=flat-square)
- [ben-vargas/ai-sdk-provider-codex-cli](https://github.com/ben-vargas/ai-sdk-provider-codex-cli) - Vercel AI SDK provider for Codex. Use Codex in your AI applications. ![GitHub stars](https://img.shields.io/github/stars/ben-vargas/ai-sdk-provider-codex-cli?style=flat-square)
- [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) - Wrap Codex, Claude Code, Gemini CLI as OpenAI-compatible API endpoints. Multi-account load balancing, streaming. ![GitHub stars](https://img.shields.io/github/stars/router-for-me/CLIProxyAPI?style=flat-square)
- [codingmoh/open-codex](https://github.com/codingmoh/open-codex) - Open-source Codex-inspired CLI running 100% locally with Ollama. No API key required, offline capable. ![GitHub stars](https://img.shields.io/github/stars/codingmoh/open-codex?style=flat-square)
- [lich0821/ccNexus](https://github.com/lich0821/ccNexus) - Intelligent API gateway for Claude Code and Codex CLI. Rotate endpoints, monitor usage, seamlessly integrate OpenAI, Gemini, and others. ![GitHub stars](https://img.shields.io/github/stars/lich0821/ccNexus?style=flat-square)
- [lzjever/air-gapped](https://github.com/lzjever/air-gapped) - Portable Codex CLI + vLLM for air-gapped/offline use. ![GitHub stars](https://img.shields.io/github/stars/lzjever/air-gapped?style=flat-square)
- [maksimzayats/acodex](https://github.com/maksimzayats/acodex) - Typed Python SDK for the Codex CLI (sync/async, streaming JSONL events, structured items). ![GitHub stars](https://img.shields.io/github/stars/maksimzayats/acodex?style=flat-square)
- [icebear0828/codex-proxy](https://github.com/icebear0828/codex-proxy) - Lightweight local relay that converts Codex Desktop's Responses API to multiple protocol interfaces (OpenAI, Anthropic, Gemini). ![GitHub stars](https://img.shields.io/github/stars/icebear0828/codex-proxy?style=flat-square)
- [lidge-jun/opencodex](https://github.com/lidge-jun/opencodex) - Universal local provider gateway letting Codex CLI, App, and SDK run Claude, Gemini, DeepSeek, Ollama, and other models with multi-account pooling. ![GitHub stars](https://img.shields.io/github/stars/lidge-jun/opencodex?style=flat-square)
- [Edward-lyz/codex-mixin](https://github.com/Edward-lyz/codex-mixin) - Cross-platform local gateway that mixes custom third-party model providers alongside your official ChatGPT subscription in Codex CLI and Desktop. ![GitHub stars](https://img.shields.io/github/stars/Edward-lyz/codex-mixin?style=flat-square)
- [vayungodara/cliproxy-rs](https://github.com/vayungodara/cliproxy-rs) - Single-binary Rust port of CLIProxyAPI routing DeepSeek, GLM, Kimi, and OpenRouter into Codex CLI with a built-in quota dashboard. ![GitHub stars](https://img.shields.io/github/stars/vayungodara/cliproxy-rs?style=flat-square)
- [geeks-accelerator/ollama-herd](https://github.com/geeks-accelerator/ollama-herd) - Self-hosted OpenAI Responses API router distributing Codex CLI workloads across local Ollama and MLX instances on your LAN. ![GitHub stars](https://img.shields.io/github/stars/geeks-accelerator/ollama-herd?style=flat-square)
- [miniLV/Jev-Auto-Router](https://github.com/miniLV/Jev-Auto-Router) - Turn-pinned model and reasoning-effort routing proxy built specifically for Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/miniLV/Jev-Auto-Router?style=flat-square)
- [raullenchai/Rapid-MLX](https://github.com/raullenchai/Rapid-MLX) - Apple-Silicon-native MLX inference server exposing OpenAI `/v1/responses` and `rapid-mlx launch codex` for local models without client adapters. ![GitHub stars](https://img.shields.io/github/stars/raullenchai/Rapid-MLX?style=flat-square)

## CI/CD & Automation

Use `codex exec` for non-interactive automation in pipelines.

- [Adashuai5/quota-autopilot](https://github.com/Adashuai5/quota-autopilot) - Schedule background Codex and Claude Code tasks around subscription quota, reset windows, and recent human activity. ![GitHub stars](https://img.shields.io/github/stars/Adashuai5/quota-autopilot?style=flat-square)
- [onurkanbakirci/awesome-codex-automations](https://github.com/onurkanbakirci/awesome-codex-automations) - 35 automation recipes organized by category: code quality, CI/CD, releases, deps, security. ![GitHub stars](https://img.shields.io/github/stars/onurkanbakirci/awesome-codex-automations?style=flat-square)
- [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) - Local-first software factory running Codex CLI in isolated sandboxes with offline deterministic verification gates and commit-level human approval. ![GitHub stars](https://img.shields.io/github/stars/agentrail-co/software-factory?style=flat-square)
- [zhuhaow/codex-fixes](https://github.com/zhuhaow/codex-fixes) - Diagnostic CLI that checks local Codex CLI installations for known issues and applies community-maintained fixes. ![GitHub stars](https://img.shields.io/github/stars/zhuhaow/codex-fixes?style=flat-square)
- [benthompsondev/usageloop](https://github.com/benthompsondev/usageloop) - Opt-in scheduler for starting and rolling five-hour Codex allowance windows on Windows and Linux with banked-reset reminders. ![GitHub stars](https://img.shields.io/github/stars/benthompsondev/usageloop?style=flat-square)


### Patterns

```bash
# Run Codex in CI to auto-fix lint errors
codex exec --sandbox workspace-write "Fix all ESLint errors in src/"

# Generate PR descriptions from diffs
git diff main | codex exec "Write a PR description for these changes"

# Pipe output for processing
codex exec "List all TODO comments" --ephemeral | sort
```

## Cross-Agent Tools

Tools that bridge Codex with other AI coding agents.

- [DeepMyst/Mysti](https://github.com/DeepMyst/Mysti) - Universal agent orchestrator. Route tasks between Codex, Claude Code, and Gemini CLI based on model strengths. ![GitHub stars](https://img.shields.io/github/stars/DeepMyst/Mysti?style=flat-square)
- [athola/skrills](https://github.com/athola/skrills) - Cross-platform skill format. Write once, use in Codex and Claude Code. ![GitHub stars](https://img.shields.io/github/stars/athola/skrills?style=flat-square)
- [jcputney/agent-peer-review](https://github.com/jcputney/agent-peer-review) - Codex reviews Claude Code's output (and vice versa). Catches model-specific blind spots. ![GitHub stars](https://img.shields.io/github/stars/jcputney/agent-peer-review?style=flat-square)
- [abhishekgahlot2/codex-claude-bridge](https://github.com/abhishekgahlot2/codex-claude-bridge) - Run Codex and Claude Code in tandem on the same codebase. ![GitHub stars](https://img.shields.io/github/stars/abhishekgahlot2/codex-claude-bridge?style=flat-square)
- [lbb00/ai-rules-sync](https://github.com/lbb00/ai-rules-sync) - Sync AGENTS.md ↔ CLAUDE.md ↔ .cursorrules. One source, all formats. ![GitHub stars](https://img.shields.io/github/stars/lbb00/ai-rules-sync?style=flat-square)
- [chenhg5/cc-connect](https://github.com/chenhg5/cc-connect) - Bridge Codex/Claude Code to 10 messaging platforms (Telegram, Slack, DingTalk, WeChat Work, LINE). No public IP required. ![GitHub stars](https://img.shields.io/github/stars/chenhg5/cc-connect?style=flat-square)
- [SeemSeam/claude_codex_bridge](https://github.com/SeemSeam/claude_codex_bridge) - Real-time multi-AI collaboration: Claude, Codex, Gemini in simultaneous split-pane sessions with persistent context. ![GitHub stars](https://img.shields.io/github/stars/SeemSeam/claude_codex_bridge?style=flat-square)
- [dsifry/metaswarm](https://github.com/dsifry/metaswarm) - Self-improving multi-agent orchestration: 18 agents, 13 skills, TDD enforcement, quality gates. ![GitHub stars](https://img.shields.io/github/stars/dsifry/metaswarm?style=flat-square)
- [pchalasani/claude-code-tools](https://github.com/pchalasani/claude-code-tools) - Practical productivity tools for Claude Code and Codex CLI: session management, terminal automation, voice integration. ![GitHub stars](https://img.shields.io/github/stars/pchalasani/claude-code-tools?style=flat-square)
- [op7418/Claude-to-IM-skill](https://github.com/op7418/Claude-to-IM-skill) - Bridge Claude Code / Codex to IM platforms. Chat with AI coding agents from Telegram, Discord, or Feishu/Lark. ![GitHub stars](https://img.shields.io/github/stars/op7418/Claude-to-IM-skill?style=flat-square)
- [Leoyang183/sync-agents-settings](https://github.com/Leoyang183/sync-agents-settings) - Sync MCP server configs from Claude Code to Gemini CLI, Codex CLI, OpenCode, Kiro, Cursor. One command, all agents. ![GitHub stars](https://img.shields.io/github/stars/Leoyang183/sync-agents-settings?style=flat-square)
- [oil-oil/codex](https://github.com/oil-oil/codex) - Claude Code skill for delegating coding tasks to Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/oil-oil/codex?style=flat-square)
- [josstei/maestro-orchestrate](https://github.com/josstei/maestro-orchestrate) - Multi-agent orchestration platform for Gemini CLI, Claude Code, and Codex - 22 specialists, parallel subagents, persistent sessions. ![GitHub stars](https://img.shields.io/github/stars/josstei/maestro-orchestrate?style=flat-square)
- [catlog22/maestro-flow](https://github.com/catlog22/maestro-flow) - Workflow orchestration with Codex and other CLI backends; successor to the archived Claude Code Workflow. ![GitHub stars](https://img.shields.io/github/stars/catlog22/maestro-flow?style=flat-square)
- [reason-machines/reason-network](https://github.com/reason-machines/reason-network) - Peer-to-peer network enabling Codex, Claude Code, Cursor, and Gemini CLI sessions across machines and teammates to discover and message each other. ![GitHub stars](https://img.shields.io/github/stars/reason-machines/reason-network?style=flat-square)
- [alookai/alook](https://github.com/alookai/alook) - Local-first group chat workspace where humans collaborate with Codex, Claude Code, and Cursor agents in shared rooms. ![GitHub stars](https://img.shields.io/github/stars/alookai/alook?style=flat-square)
- [raysonmeng/agent-bridge](https://github.com/raysonmeng/agent-bridge) - Local bidirectional bridge enabling live peer collaboration, mid-turn review, and quota handoff between Claude Code and Codex in one session. ![GitHub stars](https://img.shields.io/github/stars/raysonmeng/agent-bridge?style=flat-square)
- [aindeev/agent-chrome-relay](https://github.com/aindeev/agent-chrome-relay) - Lets Codex, Claude Code, and Cursor interact with your signed-in macOS Chrome browser in background tabs. ![GitHub stars](https://img.shields.io/github/stars/aindeev/agent-chrome-relay?style=flat-square)
- [splashxmoon/friday-code](https://github.com/splashxmoon/friday-code) - Cross-agent swarm runner coordinating your logged-in Codex, Claude Code, and local models on shared engineering tasks. ![GitHub stars](https://img.shields.io/github/stars/splashxmoon/friday-code?style=flat-square)
- [saksham10arora-dotcom/ecx](https://github.com/saksham10arora-dotcom/ecx) - Shared local memory, danger guard, and mobile access layer bridging Codex (`AGENTS.md`), Claude Code, Cursor, and OpenCode. ![GitHub stars](https://img.shields.io/github/stars/saksham10arora-dotcom/ecx?style=flat-square)
- [ParthJadhav/SpaceO](https://github.com/ParthJadhav/SpaceO) - Gives Codex (`spaceo setup --client codex`) its own virtual macOS display for GUI testing without taking over your cursor or screen. ![GitHub stars](https://img.shields.io/github/stars/ParthJadhav/SpaceO?style=flat-square)
- [aytzey/showagent](https://github.com/aytzey/showagent) - Terminal session picker that converts and transfers live conversation context natively between Codex, Claude Code, Gemini CLI, and OpenCode. ![GitHub stars](https://img.shields.io/github/stars/aytzey/showagent?style=flat-square)
- [codecast-sh/codecast](https://github.com/codecast-sh/codecast) - Syncs Codex, Claude Code, and Cursor sessions across machines and switches active tasks mid-flight (`cast switch --agent codex`). ![GitHub stars](https://img.shields.io/github/stars/codecast-sh/codecast?style=flat-square)
- [slash9494/ai-config-sync-manager](https://github.com/slash9494/ai-config-sync-manager) - Continuous, lossless bidirectional sync of rules, skills, agents, MCP servers, hooks, and permissions between Claude Code and Codex. ![GitHub stars](https://img.shields.io/github/stars/slash9494/ai-config-sync-manager?style=flat-square)
- [alexsergivan/kwant](https://github.com/alexsergivan/kwant) - Self-hosted AGPL-3.0 multi-bot team workspace running Codex (`KWNT_CLIS=claude,codex`, `codex login --device-auth`), Claude, and Grok CLI accounts with handoffs, approvals, and schedules. ![GitHub stars](https://img.shields.io/github/stars/alexsergivan/kwant?style=flat-square)
- [LumioGames/LumioAgentSpec](https://github.com/LumioGames/LumioAgentSpec) - Spec-driven `.spec/` and `AGENTS.md` project framework installable via `npx plugins add LumioGames/LumioAgentSpec` for switching across Codex CLI and other agents (`/lumio:init` scaffolding is currently Claude Code-only). ![GitHub stars](https://img.shields.io/github/stars/LumioGames/LumioAgentSpec?style=flat-square)

## Monitoring & Analytics

- [lorytek/PulseMeter](https://github.com/lorytek/PulseMeter) - Windows tray app showing Codex usage limits, reset credits, and local project usage estimates. ![GitHub stars](https://img.shields.io/github/stars/lorytek/PulseMeter?style=flat-square)
- [graykode/abtop](https://github.com/graykode/abtop) - Like htop but for AI coding agents. Monitor Claude Code and Codex CLI sessions, tokens, context window, rate limits in real-time. ![GitHub stars](https://img.shields.io/github/stars/graykode/abtop?style=flat-square)
- [fahd09/watchtower](https://github.com/fahd09/watchtower) - Monitor, inspect, and debug all API traffic between AI coding agents and their APIs with a real-time web dashboard. ![GitHub stars](https://img.shields.io/github/stars/fahd09/watchtower?style=flat-square)
- [NihilDigit/waybar-ai-usage](https://github.com/NihilDigit/waybar-ai-usage) - Waybar widget showing real-time Codex token usage and costs. Linux desktop integration. ![GitHub stars](https://img.shields.io/github/stars/NihilDigit/waybar-ai-usage?style=flat-square)
- [yoavf/ai-sessions-mcp](https://github.com/yoavf/ai-sessions-mcp) - MCP server that tracks session history, token usage, and cost across agents. ![GitHub stars](https://img.shields.io/github/stars/yoavf/ai-sessions-mcp?style=flat-square)
- [HizTam/codex-history-viewer](https://github.com/HizTam/codex-history-viewer) - Browse and search past Codex sessions with full context. ![GitHub stars](https://img.shields.io/github/stars/HizTam/codex-history-viewer?style=flat-square)
- [steipete/CodexBar](https://github.com/steipete/CodexBar) - macOS menu bar app showing usage stats for Codex, Claude, Cursor, Gemini without login. On-device parsing. ![GitHub stars](https://img.shields.io/github/stars/steipete/CodexBar?style=flat-square)
- [ccusage/ccusage](https://github.com/ccusage/ccusage) - Analyze local Codex and Claude Code usage with CLI reports and token-cost breakdowns. ![GitHub stars](https://img.shields.io/github/stars/ccusage/ccusage?style=flat-square)
- [junhoyeo/tokscale](https://github.com/junhoyeo/tokscale) - CLI + TUI + web dashboard tracking token usage across 16+ AI coding platforms. Rust core, contribution graphs, leaderboard. ![GitHub stars](https://img.shields.io/github/stars/junhoyeo/tokscale?style=flat-square)
- [Atoll92/agent-standup](https://github.com/Atoll92/agent-standup) - Local live status board (VS Code, terminal, desktop) showing which Codex and Claude Code sessions are working, blocked, or waiting. ![GitHub stars](https://img.shields.io/github/stars/Atoll92/agent-standup?style=flat-square)
- [vivekchand/clawmetry](https://github.com/vivekchand/clawmetry) - Self-hosted observability dashboard and kill switch reading local Codex, Claude Code, and Cursor logs for tool calls, tokens, and spend. ![GitHub stars](https://img.shields.io/github/stars/vivekchand/clawmetry?style=flat-square)
- [koorchik/swarmy](https://github.com/koorchik/swarmy) - Real-time terminal analytics dashboard reading Codex rollouts alongside Claude Code and Antigravity for live threads, API-equivalent spend, and weekly limits. ![GitHub stars](https://img.shields.io/github/stars/koorchik/swarmy?style=flat-square)
- [Lyl101010/antigravity-codex-monitor](https://github.com/Lyl101010/antigravity-codex-monitor) - Native Antigravity MCP App side-panel monitor and launcher for dispatching and steering concurrent local Codex CLI runs. ![GitHub stars](https://img.shields.io/github/stars/Lyl101010/antigravity-codex-monitor?style=flat-square)
- [nickelsec/bough](https://github.com/nickelsec/bough) - Single Go binary reading local Codex CLI and Claude Code session logs to map tasks, commits, keyboard time, and token cost offline. ![GitHub stars](https://img.shields.io/github/stars/nickelsec/bough?style=flat-square)
- [Necmttn/ax](https://github.com/Necmttn/ax) - Local-first agent experience and telemetry graph over Codex and Claude Code history with cost, skill/hook, and recall views. ![GitHub stars](https://img.shields.io/github/stars/Necmttn/ax?style=flat-square)
- [poweruserz/OpenTokenUsage](https://github.com/poweruserz/OpenTokenUsage) - Windows 11 tray and taskbar monitor tracking live Codex and Claude Code sessions, weekly/5-hour limits, pace, and project costs. ![GitHub stars](https://img.shields.io/github/stars/poweruserz/OpenTokenUsage?style=flat-square)
- [jeongwookie/WhereMyTokens](https://github.com/jeongwookie/WhereMyTokens) - Local-first Windows tray monitor for Codex and Claude Code token usage, cache efficiency, costs, and rate limits. ![GitHub stars](https://img.shields.io/github/stars/jeongwookie/WhereMyTokens?style=flat-square)
- [sarthwa8/penny](https://github.com/sarthwa8/penny) - Local MIT CLI reading `~/.codex/sessions` (`CODEX_HOME`) for Codex usage and plan limits, line-level AI blame, `AGENTS.md` notes, and cross-agent handoffs (`penny pickup --to codex`). ![GitHub stars](https://img.shields.io/github/stars/sarthwa8/penny?style=flat-square)

## Docker & Sandboxing

- [Codex Universal](https://github.com/openai/codex-universal) - Official Docker base image. Pre-configured sandbox, multi-language support. ![GitHub stars](https://img.shields.io/github/stars/openai/codex-universal?style=flat-square)
- [libops/cli-sandbox](https://github.com/libops/cli-sandbox) - Docker sandbox container for Claude Code, Codex, Gemini CLI, and OpenCode. ![GitHub stars](https://img.shields.io/github/stars/libops/cli-sandbox?style=flat-square)
- [itscooleric/clide](https://github.com/itscooleric/clide) - Dockerized agentic terminal - Claude Code, Copilot, Codex CLI in one sandboxed container with egress firewall and web terminal. ![GitHub stars](https://img.shields.io/github/stars/itscooleric/clide?style=flat-square)
- [madarco/agentbox](https://github.com/madarco/agentbox) - Run Codex and Claude Code in isolated local Docker or VM sandboxes using your own skills, memories, and subscriptions. ![GitHub stars](https://img.shields.io/github/stars/madarco/agentbox?style=flat-square)
- [intentic/intentic](https://github.com/intentic/intentic) - Self-hosted browser workspace running parallel `codex exec` agents in isolated Docker containers and Git worktrees. ![GitHub stars](https://img.shields.io/github/stars/intentic/intentic?style=flat-square)
- [mostafasudo/worktree-compose](https://github.com/mostafasudo/worktree-compose) - Zero-config Docker Compose manager and MCP server giving each parallel Codex Git worktree isolated ports, containers, and databases. ![GitHub stars](https://img.shields.io/github/stars/mostafasudo/worktree-compose?style=flat-square)
- [Kernel-Hunter/mudroom](https://github.com/Kernel-Hunter/mudroom) - macOS app and CLI running Codex CLI inside a local Linux micro-VM on a copy-on-write clone of your repo with PR-style diff review. ![GitHub stars](https://img.shields.io/github/stars/Kernel-Hunter/mudroom?style=flat-square)
- [finogeeks/finsafe](https://github.com/finogeeks/finsafe) - OS-enforced zero-trust sandboxing for Codex CLI across Windows, macOS, and Linux, including a Windows Codex app-server wrapper. ![GitHub stars](https://img.shields.io/github/stars/finogeeks/finsafe?style=flat-square)

## Account & Auth

- [Ducksss/codex-profiles](https://github.com/Ducksss/codex-profiles) - Run Codex CLI with named CODEX_HOME profiles that keep account configuration and local session state separate. ![GitHub stars](https://img.shields.io/github/stars/Ducksss/codex-profiles?style=flat-square)
- [jlcodes99/cockpit-tools](https://github.com/jlcodes99/cockpit-tools) - Universal AI IDE account manager for Codex, GitHub Copilot, Windsurf, Kiro, Cursor, Gemini CLI. Multi-account switching, quota monitoring. ![GitHub stars](https://img.shields.io/github/stars/jlcodes99/cockpit-tools?style=flat-square)
- [qxcnm/Codex-Manager](https://github.com/qxcnm/Codex-Manager) - Codex CLI account management and switching tool with local gateway forwarding. ![GitHub stars](https://img.shields.io/github/stars/qxcnm/Codex-Manager?style=flat-square)
- [numman-ali/opencode-openai-codex-auth](https://github.com/numman-ali/opencode-openai-codex-auth) - Use your ChatGPT Plus/Pro subscription as a Codex auth source. The most popular auth tool. ![GitHub stars](https://img.shields.io/github/stars/numman-ali/opencode-openai-codex-auth?style=flat-square)
- [Lampese/codex-switcher](https://github.com/Lampese/codex-switcher) - Switch between multiple OpenAI accounts. Useful for work/personal separation. ![GitHub stars](https://img.shields.io/github/stars/Lampese/codex-switcher?style=flat-square)
- [bashar94/codex-cli-account-switcher](https://github.com/bashar94/codex-cli-account-switcher) - Simple account switcher with profile support. ![GitHub stars](https://img.shields.io/github/stars/bashar94/codex-cli-account-switcher?style=flat-square)
- [bddiudiu/cpa-codex-auth-sweep-cliproxy](https://github.com/bddiudiu/cpa-codex-auth-sweep-cliproxy) - Auth proxy for enterprise SSO environments. ![GitHub stars](https://img.shields.io/github/stars/bddiudiu/cpa-codex-auth-sweep-cliproxy?style=flat-square)
- [Loongphy/codex-auth](https://github.com/Loongphy/codex-auth) - CLI to switch and manage multiple Codex accounts with usage stats and automatic switching. ![GitHub stars](https://img.shields.io/github/stars/Loongphy/codex-auth?style=flat-square)
- [burakdede/aisw](https://github.com/burakdede/aisw) - AI Switcher (aisw) - CLI utility to manage multiple accounts for Claude Code, Codex CLI, and Gemini CLI. ![GitHub stars](https://img.shields.io/github/stars/burakdede/aisw?style=flat-square)
- [liuzhao1225/codex-account-switcher](https://github.com/liuzhao1225/codex-account-switcher) - Native macOS and Windows menu bar app for switching local Codex CLI and Desktop accounts and monitoring 5-hour/weekly quotas. ![GitHub stars](https://img.shields.io/github/stars/liuzhao1225/codex-account-switcher?style=flat-square)
- [errhythm/ccswap](https://github.com/errhythm/ccswap) - Terminal dashboard and CLI managing multiple Codex CLI and Claude Code logins with automatic quota-aware account rotation. ![GitHub stars](https://img.shields.io/github/stars/errhythm/ccswap?style=flat-square)
- [agentrhq/authsome](https://github.com/agentrhq/authsome) - Local credential gateway and encrypted vault injecting OAuth2 or API keys at request time so Codex never reads raw credentials. ![GitHub stars](https://img.shields.io/github/stars/agentrhq/authsome?style=flat-square)
- [Holden-Lin/claudex-switch](https://github.com/Holden-Lin/claudex-switch) - Source-available local CLI multi-account launcher for Codex and Claude Code with isolated `--run` sessions and a live quota dashboard. ![GitHub stars](https://img.shields.io/github/stars/Holden-Lin/claudex-switch?style=flat-square)
- [frndchagas/codex-account](https://github.com/frndchagas/codex-account) - Switch between multiple Codex CLI accounts without signing out or triggering server-side token revocation. ![GitHub stars](https://img.shields.io/github/stars/frndchagas/codex-account?style=flat-square)

## Tutorials & Articles

- [Codex Windows Permissions Guide](https://tgwise.com/guides/codex-windows-permissions/) - Community guide to approval prompts, sandbox modes, and checking effective Windows permissions.
- [How Codex is Built (Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) - Deep technical dive into Codex's architecture. Rust, sandboxing, the TUI. Essential reading.
- [Dogfood: Codex Builds Codex (Stack Overflow)](https://stackoverflow.blog/2026/02/24/dogfood-so-nutritious-it-s-building-the-future-of-sdlcs/) - How the Codex team uses their own tool. Real-world workflow patterns.
- [How Codex Team Uses Their Agent (Every)](https://every.to/podcast/transcript-how-openai-s-codex-team-uses-their-coding-agent) - Transcript of the team discussing daily usage, tips, and antipatterns.
- [Why Humans are AI's Biggest Bottleneck (Lenny's Newsletter)](https://www.lennysnewsletter.com/p/why-humans-are-ais-biggest-bottleneck) - Broader perspective on AI coding agents, with Codex as a case study.
- [Apidog: OpenAI Codex CLI](https://apidog.com/blog/openai-codex-cli/) - API-focused guide. Good for integrating Codex into existing toolchains.
- [First Few Days with Codex CLI (Aman Mittal)](https://amanhimself.dev/blog/first-few-days-with-codex-cli/) - Developer diary covering setup friction, AGENTS.md discovery, and honest first impressions.
- [Codex CLI Quick Start: AGENTS.md, Prompts, Safety (JP Caparas)](https://jpcaparas.medium.com/codex-cli-quick-start-agents-md-better-prompts-safer-runs-36d7060fcf68) - Focused guide on writing effective AGENTS.md files, prompt structuring, and approval-mode safety settings.
- [From Broken Install to Multi-Agent Orchestration (Reza Rezvani)](https://alirezarezvani.medium.com/openai-codex-cli-from-broken-install-to-multi-agent-orchestration-production-guide-07d8b7d513ef) - Battle-tested production guide from common install failures to multi-agent fan-out patterns.
- [Commands, Agents, and Advanced Workflows (Another Coding Blog)](https://www.anothercodingblog.com/p/working-with-openais-codex-cli-commands) - Full walkthrough of commands, AGENTS.md, subagent orchestration, MCP server setup, and CI/CD integration.
- [Porting Skills to OpenAI Codex (fsck.com)](https://blog.fsck.com/2025/10/27/skills-for-openai-codex/) - Deep-dive on porting Claude Code's skills system to Codex CLI with a working SKILL.md authoring walkthrough.
- [Skills in OpenAI Codex (fsck.com)](https://blog.fsck.com/2025/12/19/codex-skills/) - Follow-up covering the official skills feature flag launch, skill discovery, and invocation syntax.
- [Codex CLI Automation: 3 Workflow Patterns (SmartScope)](https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-automation-workflow-patterns/) - Production-ready automation patterns: GitHub Actions integration, cron-triggered runs, and CI pipeline embedding.
- [How to Run Codex CLI Safely in GitHub Actions (SmartScope)](https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-github-actions/) - Security-focused guide to sandboxing Codex in CI, secret management, and approval policy configuration.
- [Deployment Workflows with Codex CLI (DeployHQ)](https://www.deployhq.com/blog/getting-started-with-openai-codex-cli-ai-powered-code-generation-from-your-terminal) - Deployment-focused guide with practical examples for CI/CD pipelines and code review automation.
- [Phelan164/codex-howto](https://github.com/Phelan164/codex-howto) - Engineering-first OpenAI Codex curriculum with 14 modules, 9 installable skills, reproducible benchmarks, and review workflows. ![GitHub stars](https://img.shields.io/github/stars/Phelan164/codex-howto?style=flat-square)
- [Codex CLI Reference (turboai.dev)](https://www.turboai.dev/docs/codex) - Release-tracked unofficial Codex CLI reference generated from source: hooks, plugins, `config.toml` keys, sandbox modes, and environment variables.
- [How to Stop Codex Reading .env Files (VariantGate)](https://variantgate.com/articles/stop-codex-reading-env-files) - Reproducible security walkthrough covering sandbox `.env` read behavior, permission profile `deny` rules, and remaining exposure vectors.
- [Codex CLI on Windows: Install and Fix 'Not Recognized' (khadim.tech)](https://khadim.tech/blog/codex-windows) - Windows 11 walkthrough covering the PowerShell installer, PATH fixes, sandbox setup prompts, and the `/permissions` menu.
- [lsszz2100/Codex_King](https://github.com/lsszz2100/Codex_King) - Korean Codex CLI guide (`GPT & Codex 100`) progressing from installation to a one-person SaaS, covering `config.toml`, `AGENTS.md`, MCP, Skills, Hooks, and the SDK. ![GitHub stars](https://img.shields.io/github/stars/lsszz2100/Codex_King?style=flat-square)

## Videos & Podcasts

*Know a great video or podcast episode about Codex CLI? [Submit it!](https://github.com/RoggeOhta/awesome-codex-cli/issues/new)*

## Comparisons

### Codex CLI vs Claude Code vs Gemini CLI

| Feature                  | Codex CLI                                                                        | Claude Code                        | Gemini CLI                                                                           |
| ------------------------ | -------------------------------------------------------------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------ |
| **Language**             | Rust                                                                             | TypeScript                         | Python                                                                               |
| **License**              | Apache-2.0                                                                       | Proprietary                        | Apache-2.0                                                                           |
| **Pricing**              | ChatGPT Pro $20/mo or API usage                                                  | Max $100/mo or API usage           | Free (Gemini API)                                                                    |
| **Config file**          | `config.toml`                                                                    | `settings.json`                    | `settings.json`                                                                      |
| **Project instructions** | `AGENTS.md`                                                                      | `CLAUDE.md`                        | `GEMINI.md`                                                                          |
| **Sandbox**              | Seatbelt/Landlock/Bubblewrap                                                     | macOS Seatbelt, Linux containers   | Docker-based                                                                         |
| **Multi-agent**          | Built-in (6 parallel threads)                                                    | Subagent spawning                  | Limited                                                                              |
| **Skills**               | `SKILL.md` files                                                                 | Slash-command skills               | N/A                                                                                  |
| **Plugins**              | `.codex-plugin/` bundles                                                         | N/A                                | Extensions                                                                           |
| **Hooks**                | Shell scripts (beta)                                                             | Pre/post hooks                     | N/A                                                                                  |
| **MCP support**          | Client + Server                                                                  | Client only                        | Client only                                                                          |
| **IDE**                  | VS Code, Neovim, Emacs, Zed                                                      | VS Code, JetBrains, Web            | VS Code                                                                              |
| **Auth**                 | ChatGPT sub or API key                                                           | Anthropic API key                  | Google account                                                                       |
| **Models**               | GPT-5.x, o-series                                                                | Claude 4.x                         | Gemini 2.x                                                                           |
| **Non-interactive**      | `codex exec`                                                                     | `claude -p`                        | `gemini exec`                                                                        |
| **Context window**       | 200k tokens                                                                      | 200k tokens                        | 1M tokens                                                                            |
| **Image input**          | Yes                                                                              | Yes                                | Yes                                                                                  |
| **GitHub stars**         | ![](https://img.shields.io/github/stars/openai/codex?style=flat-square)          | Closed source                      | ![](https://img.shields.io/github/stars/google-gemini/gemini-cli?style=flat-square)  |
| **Ecosystem size**       | Growing (plugins, skills, subagents)                                             | Mature (MCP, skills, hooks)        | Early (extensions)                                                                   |

### Related Comparisons

- [Hacker News Discussion](https://news.ycombinator.com/item?id=43708025) - Community comparison thread with real-world experiences.
- [Reddit AMA with Codex Team](https://www.reddit.com/r/ChatGPT/comments/1ko3tp1/ama_with_openai_codex_team/) - Team answers questions about design decisions and how Codex differs from alternatives.
- [duanyytop/agents-radar](https://github.com/duanyytop/agents-radar) - Side-by-side benchmark of terminal AI agents on real coding tasks. ![GitHub stars](https://img.shields.io/github/stars/duanyytop/agents-radar?style=flat-square)
- [Codex vs Claude Code (Builder.io)](https://www.builder.io/blog/codex-vs-claude-code) - Side-by-side comparison with concrete benchmarks and use-case recommendations.
- [Claude Code vs OpenAI Codex (Northflank)](https://northflank.com/blog/claude-code-vs-openai-codex) - Infrastructure-focused comparison covering deployment scenarios and cloud sandbox use cases.
- [Claude Code vs Codex vs Gemini Code Assist (Educative)](https://www.educative.io/blog/claude-code-vs-codex-vs-gemini-code-assist) - Three-way comparison covering benchmarks, pricing, IDE integrations, and developer experience.
- [Testing AI Coding Agents Benchmark (Render)](https://render.com/blog/ai-coding-agents-benchmark) - Real-world benchmark from Render comparing all major terminal coding agents on actual deployment and build tasks.
- [Codex vs Gemini CLI (UI Bakery)](https://uibakery.io/blog/codex-vs-gemini-cli) - Head-to-head comparison focusing on developer tooling, context window, and free tier access.

## Community

- [GitHub Discussions](https://github.com/openai/codex/discussions) - Official discussion forum. Feature requests, bug reports, tips.
- [Reddit r/ChatGPT](https://www.reddit.com/r/ChatGPT/) - Active discussions about Codex CLI in the broader ChatGPT community.
- [OpenAI Developer Forum](https://community.openai.com/) - Official OpenAI community with Codex-specific threads.
- [@OpenAIDevs on X](https://x.com/OpenAIDevs) - Official announcements and tips.

### People to Follow

Codex CLI team members and frequent contributors:

- [@thsottiaux](https://x.com/thsottiaux) - Tibo, Codex team.
- [@embirico](https://x.com/embirico) - Embiricos, Codex team.
- [@jxnlco](https://x.com/jxnlco) - Jason, Codex team.
- [@romainhuet](https://x.com/romainhuet) - Romain Huet, OpenAI DevRel.
- [@dkundel](https://x.com/dkundel) - Dominik Kundel, OpenAI DevRel.
- [@fouadmatin](https://x.com/fouadmatin) - Fouad Matin, Codex team.
- [@bolinfest](https://x.com/bolinfest) - Bolin Fest, Codex team.

## Shell & Terminal

- [gravtice/ohmyzsh-ai-cli-plugins](https://github.com/gravtice/ohmyzsh-ai-cli-plugins) - Oh My Zsh plugins for AI coding agents. ![GitHub stars](https://img.shields.io/github/stars/gravtice/ohmyzsh-ai-cli-plugins?style=flat-square)
- [sadjow/codex-cli-nix](https://github.com/sadjow/codex-cli-nix) - Nix flake for reproducible Codex CLI installation. ![GitHub stars](https://img.shields.io/github/stars/sadjow/codex-cli-nix?style=flat-square)
- [MengnanTech/SplitMux](https://github.com/MengnanTech/SplitMux) - macOS terminal multiplexer with Claude Code and Codex CLI agent integration. ![GitHub stars](https://img.shields.io/github/stars/MengnanTech/SplitMux?style=flat-square)
- [yuuichieguchi/Calyx](https://github.com/yuuichieguchi/Calyx) - Native macOS terminal built on libghostty for running and supervising parallel Codex CLI and other coding-agent panes. ![GitHub stars](https://img.shields.io/github/stars/yuuichieguchi/Calyx?style=flat-square)
- [jonmosco/tmux-canopy](https://github.com/jonmosco/tmux-canopy) - Daemon-free tmux sidebar reading Codex hooks to show which agent panes are running or waiting for input. ![GitHub stars](https://img.shields.io/github/stars/jonmosco/tmux-canopy?style=flat-square)
- [aduverger/lumiere](https://github.com/aduverger/lumiere) - Terminal diff viewer with live two-way review threads for Codex CLI, including a built-in Codex skill installer (`lumiere skill setup`) for Git, Jujutsu, and GitHub PRs. ![GitHub stars](https://img.shields.io/github/stars/aduverger/lumiere?style=flat-square)

## Remote Access

- [PleasePrompto/ductor](https://github.com/PleasePrompto/ductor) - Control Claude Code, Codex CLI, and Gemini CLI from Telegram. Live streaming, persistent memory, cron jobs, webhooks, Docker sandboxing. ![GitHub stars](https://img.shields.io/github/stars/PleasePrompto/ductor?style=flat-square)
- [K9i-0/sozoro](https://github.com/K9i-0/sozoro) - Sozoro (formerly CC Pocket) - self-hosted, mobile-first ADE for driving local Codex, Claude Code, and Antigravity sessions from iPhone, Android, iPad, and Mac. ![GitHub stars](https://img.shields.io/github/stars/K9i-0/sozoro?style=flat-square)
- [MackDing/CodexClaw](https://github.com/MackDing/CodexClaw) - Telegram bot that proxies commands to a remote Codex instance. ![GitHub stars](https://img.shields.io/github/stars/MackDing/CodexClaw?style=flat-square)
- [demoadminjie/codex-wechat](https://github.com/demoadminjie/codex-wechat) - WeChat bridge for controlling local Codex CLI. ![GitHub stars](https://img.shields.io/github/stars/demoadminjie/codex-wechat?style=flat-square)
- [Headcrab/telecodex](https://github.com/Headcrab/telecodex) - Telegram bridge for running local Codex CLI remotely with topic-aware sessions, attachments, and streamed replies. ![GitHub stars](https://img.shields.io/github/stars/Headcrab/telecodex?style=flat-square)
- [ShunmeiCho/cc-clip](https://github.com/ShunmeiCho/cc-clip) - Paste images into remote Claude Code and Codex CLI over SSH. Clipboard bridging for macOS and Windows. ![GitHub stars](https://img.shields.io/github/stars/ShunmeiCho/cc-clip?style=flat-square)
- [chuvadenovembro/script-to-use-codex-cli-on-remote-server](https://github.com/chuvadenovembro/script-to-use-codex-cli-on-remote-server-without-visual-environment) - Headless server setup guide with auth workarounds. ![GitHub stars](https://img.shields.io/github/stars/chuvadenovembro/script-to-use-codex-cli-on-remote-server-without-visual-environment?style=flat-square)
- [Emanuele-web04/remodex](https://github.com/Emanuele-web04/remodex) - Local-first iOS app + Mac bridge for remote Codex control. Encrypted sessions, Git integration, App Store available. ![GitHub stars](https://img.shields.io/github/stars/Emanuele-web04/remodex?style=flat-square)
- [happier-dev/happier](https://github.com/happier-dev/happier) - End-to-end encrypted web, desktop, and mobile client for orchestrating local Codex, Claude Code, and other coding agents across devices. ![GitHub stars](https://img.shields.io/github/stars/happier-dev/happier?style=flat-square)
- [trina-app/trina-ax](https://github.com/trina-app/trina-ax) - Self-hosted team server exposing Codex CLI and Claude Code through browser and mobile UIs with shared skills, MCP, and per-user folder permissions. ![GitHub stars](https://img.shields.io/github/stars/trina-app/trina-ax?style=flat-square)
- [arronKler/pairfob](https://github.com/arronKler/pairfob) - QR-paired WebRTC E2EE phone remote for local Codex sessions with true PTY, diff comments, and live quota rings without a VPN or account. ![GitHub stars](https://img.shields.io/github/stars/arronKler/pairfob?style=flat-square)
- [sesori-ai/sesori_apps_monorepo](https://github.com/sesori-ai/sesori_apps_monorepo) - Source-available (FSL-1.1-ALv2) cross-device companion connecting to Codex CLI's local protocol to notify you and answer prompts remotely. ![GitHub stars](https://img.shields.io/github/stars/sesori-ai/sesori_apps_monorepo?style=flat-square)
- [EvanZhang008/open-walnut](https://github.com/EvanZhang008/open-walnut) - Self-hosted web console for Codex and Claude Code across laptops and remote dev boxes that keeps sessions alive when SSH drops. ![GitHub stars](https://img.shields.io/github/stars/EvanZhang008/open-walnut?style=flat-square)
- [MarlBurroW/sillage](https://github.com/MarlBurroW/sillage) - Desktop app and self-hosted mobile-first web UI driving native Codex CLI and Claude Code on your own machine. ![GitHub stars](https://img.shields.io/github/stars/MarlBurroW/sillage?style=flat-square)
- [LiuTianjie/LinkShell](https://github.com/LiuTianjie/LinkShell) - Remote terminal and coding-agent workspace for controlling local Codex sessions from your phone or browser. ![GitHub stars](https://img.shields.io/github/stars/LiuTianjie/LinkShell?style=flat-square)
- [almogdepaz/wolfpack](https://github.com/almogdepaz/wolfpack) - Self-hosted browser and mobile terminal manager for Codex CLI, Claude Code, and Gemini CLI across macOS and Linux hosts over Tailscale. ![GitHub stars](https://img.shields.io/github/stars/almogdepaz/wolfpack?style=flat-square)

---

## Contributing

Contributions welcome! Please read the [contribution guidelines](CONTRIBUTING.md) first.

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the authors have waived all copyright and related or neighboring rights to this work.
