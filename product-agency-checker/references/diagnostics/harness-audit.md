# Harness Audit (`harness-audit`)
الحزمة: حرفية الكود · wondelai/skills v1.0.0 · MIT

**متى تُستخدم:** Audit and harden a repository's AI coding agent harness across the 6 Software Factory Stations (Intent, Harness, Loop, Graph, Verification, Release) and place it on the Autonomy Ladder (Level 0–5). Use when you need to: (1) audit a repo's readiness for Claude Code, Codex, or Cursor using `@wondelai/harness-audit` or manual inspection, (2) diagnose why agents drift, loop, break tests, or stall in PR review, (3) fix duplicated AGENTS.md/CLAUDE.md, broken MCP configs, retired Codex settings, unguarded Stop hooks, or weak test oracles, (4) generate a verified remediation plan or scaffold starter harness files safely, or (5) climb from Level 2 paired prompting to Level 3–4 spec-driven verified loops.

**المبدأ الأساسي:** **Autonomy is earned by verification, never granted by prompt optimism.** A repository's maturity on the Autonomy Ladder (Level 0 to Level 5) is capped by its weakest safety gate: polished `AGENTS.md` files cannot compensate for missing CI, hardcoded secrets, broken MCP servers, or tests an agent can silently weaken to go green. Every audit starts with deterministic facts on disk — ideally by running `npx @wondelai/harness-audit` — pairs them with a qualitative inspection of instruction signal-to-noise and test strength, and closes every fix with a command-and-output verification ledger.

## Scoring
**Goal: 10/10.** `score = number of Quick Diagnostic rows passed` (10 rows, 1 point each).

- **9–10:** Production-grade harness (typically Autonomy Level 4–5, subject to zero blocking caps) — maintain through periodic audits and incident feedback loops.
- **7–8:** Solid Level 3 foundation — focus on oracle protection (`CODEOWNERS`), evidence-oriented PR templates, and eliminating review bottlenecks.
- **5–6:** Level 2 paired ceiling — consolidate instructions, harden permissions/hooks/MCP hygiene, and establish a single fast verification loop before scaling agent autonomy.
- **≤4:** Level 0–1 ad-hoc state — establish canonical `AGENTS.md`, deterministic local `typecheck` + `lint` + `test`, and PR-triggered CI before delegating multi-file tasks.

**Hard gating caps (blocking regardless of raw score):** hardcoded credentials or retired/bypassed permission policies cap a repo at **Level 2**; missing CI or tautological/broken tests cap it at **Level 3**; unprotected test/CI oracles cap it at **Level 4**.

## Quick Diagnostic (10 بنود)
| Question | If No | Action |
| --- | --- | --- |
| Does a single canonical root brief (`AGENTS.md`, ≤ 150 lines) exist without duplicated policy in `CLAUDE.md`? | Agents across tools follow stale or conflicting rules and waste context | Consolidate into `AGENTS.md` and reduce `CLAUDE.md` to bare `@AGENTS.md` |
| Are domain-specific rules path-scoped (`.claude/rules/*.md` with `paths:` / `.cursor/rules/*.mdc` with `globs:`)? | Every session pays context overhead for unrelated directories | Split subdirectory invariants into scoped rule files |
| Is there a versioned, valid permission policy (`.claude/settings.json` allow/deny, valid `.codex/config.toml`) with zero bypass defaults? | Agents either prompt endlessly or can invoke destructive/prod commands | Commit explicit allow/deny rules and remove retired or bypass flags |
| Are lifecycle or git hooks configured deterministically (with `stop_hook_active` guarded on any Claude `Stop` hook)? | Critical hygiene rules remain advisory suggestions agents can forget | Wire fast pre-commit or agent hooks and guard `Stop` hooks against loops |
| Are all MCP configs clean (root `.mcp.json`, no archived npm servers, no `/sse`, no hardcoded tokens) and secrets ignored/scanned? | Broken tool startup or credential leaks block safe autonomy | Clean MCP configs, update `.gitignore`, rotate exposed keys, add `gitleaks` |
| Does the repo expose a fast, reproducible verify loop (strict types, linter/formatter, lockfile, runtime pin) matching `AGENTS.md`? | Agents cannot verify their own work reliably before stopping | Add unified `typecheck` + `lint` + `test` + `build` commands and pin lockfile + runtime |
| Can two agents run in parallel without file, port, or local-DB collisions (worktrees + isolated ports/state)? | Multi-agent runs clobber edits and fail on shared ports or DB state | Add worktree tooling/docs, `.env.example` port vars, and ephemeral test state |
| Does a real, non-tautological test suite exist (zero `.only()`, empty tests, `expect(true).toBe(true)`, or `@ts-ignore` sprawl)? | Green test runs provide false confidence and let regressions ship | Delete tautologies, fix `.only()`/skips, pin observable behavior |
| Are tests, CI workflows, and agent rules protected from silent weakening (`CODEOWNERS` / branch rules / CI guard)? | An agent can edit its own oracle to satisfy the stop condition | Add `.github/CODEOWNERS` for `tests/`, `.github/`, and rule files with required review |
| Does PR-triggered CI verify lint, types, and tests, backed by an evidence-oriented PR template and gated deploys? | Unverified code merges on trust and incidents lack rollback clarity | Add PR CI workflow, `.github/pull_request_template.md`, and `needs:`-gated deploy jobs |
