<!-- النص الكامل لمهارة harness-audit من wondelai/skills عبر w-skills (436074a)، دون تعديل: SKILL.md أولًا، ثم ملفات references/ بترتيبها (2). الروابط النسبية مثل references/x.md تعني القسم «FILE: references/x.md» في هذا الملف. -->

---
name: harness-audit
description: 'Audit and harden a repository''s AI coding agent harness across the 6 Software Factory Stations (Intent, Harness, Loop, Graph, Verification, Release) and place it on the Autonomy Ladder (Level 0–5). Use when you need to: (1) audit a repo''s readiness for Claude Code, Codex, or Cursor using `@wondelai/harness-audit` or manual inspection, (2) diagnose why agents drift, loop, break tests, or stall in PR review, (3) fix duplicated AGENTS.md/CLAUDE.md, broken MCP configs, retired Codex settings, unguarded Stop hooks, or weak test oracles, (4) generate a verified remediation plan or scaffold starter harness files safely, or (5) climb from Level 2 paired prompting to Level 3–4 spec-driven verified loops.'
license: MIT
metadata:
  author: wondelai
  version: "1.0.0"
---

# Harness Audit

Audit, score, and harden the repository machinery around your coding agents — instructions, permissions, hooks, MCP configs, verification loops, worktree isolation, test oracles, and release gates — so Claude Code, OpenAI Codex, and Cursor produce reliable, verifiable changes instead of plausible-looking regressions.

## Core Principle

**Autonomy is earned by verification, never granted by prompt optimism.** A repository's maturity on the Autonomy Ladder (Level 0 to Level 5) is capped by its weakest safety gate: polished `AGENTS.md` files cannot compensate for missing CI, hardcoded secrets, broken MCP servers, or tests an agent can silently weaken to go green. Every audit starts with deterministic facts on disk — ideally by running `npx @wondelai/harness-audit` — pairs them with a qualitative inspection of instruction signal-to-noise and test strength, and closes every fix with a command-and-output verification ledger.

Two framing rules govern every audit and remediation:

- **One level per loop, capped by risk class.** Maturity belongs to a repeatable class of change (dependency bumps, bug fixes, feature work), while risk class (`low`, `medium`, `high`, `critical`) caps individual changes. Auth, payments, schema migrations, secrets, tests, and CI remain human-read even in a Level 4–5 repository.
- **Verify every claim against the live repo.** Never invent build commands, flags, or MCP package names from memory. Run every verification command and check every config key before committing it to `AGENTS.md` or CI.

## Scoring

**Goal: 10/10.** `score = number of Quick Diagnostic rows passed` (10 rows, 1 point each).

- **9–10:** Production-grade harness (typically Autonomy Level 4–5, subject to zero blocking caps) — maintain through periodic audits and incident feedback loops.
- **7–8:** Solid Level 3 foundation — focus on oracle protection (`CODEOWNERS`), evidence-oriented PR templates, and eliminating review bottlenecks.
- **5–6:** Level 2 paired ceiling — consolidate instructions, harden permissions/hooks/MCP hygiene, and establish a single fast verification loop before scaling agent autonomy.
- **≤4:** Level 0–1 ad-hoc state — establish canonical `AGENTS.md`, deterministic local `typecheck` + `lint` + `test`, and PR-triggered CI before delegating multi-file tasks.

**Hard gating caps (blocking regardless of raw score):** hardcoded credentials or retired/bypassed permission policies cap a repo at **Level 2**; missing CI or tautological/broken tests cap it at **Level 3**; unprotected test/CI oracles cap it at **Level 4**.

## Framework

### 1. Run the Deterministic Baseline First

**Core concept:** Before offering opinions, establish an objective, file-backed baseline across all six Software Factory Stations (`Intent`, `Harness`, `Loop`, `Graph`, `Verification`, `Release`).

**Why it works:** LLMs naturally flatter a codebase or fixate on whichever file was opened last. A deterministic scan measures every station uniformly, flags silent tool traps (such as backticked `` `@AGENTS.md` `` or retired Codex `approval_policy = "untrusted"`), and applies gating caps honestly.

**Key insights:**
- Run `npx @wondelai/harness-audit --format json` (or `--format terminal`) when shell execution is available; it runs 30 deterministic checks locally with zero runtime dependencies and zero telemetry.
- When running in a restricted or read-only environment without `npx`, execute the exact same 6-station inspection manually using file reads and grep.
- Always separate **repo artifacts** (observable on disk) from **org & workflow practices** (PR review queues, spec-first discipline, revert tracking — captured via `--interview` or 3–5 targeted questions).

**Tool commands:**

| Goal | Command |
| --- | --- |
| Quick terminal scorecard | `npx @wondelai/harness-audit` |
| Machine-readable JSON for agent processing | `npx @wondelai/harness-audit --format json` |
| Standalone shareable HTML report (Schematic style) | `npx @wondelai/harness-audit --format html --out harness-audit.html` |
| Tailored remediation prompt | `npx @wondelai/harness-audit --prompt --out HARNESS-FIX-PROMPT.md` |
| CI quality gate (exits 1 below threshold) | `npx @wondelai/harness-audit --ci --min-score 70 --format json` |
| Safe starter scaffolding (preview first) | `npx @wondelai/harness-audit init --dry-run --tools claude-code,cursor,codex` |

See [references/stations-and-checks.md](references/stations-and-checks.md) when executing the audit manually or interpreting any of the 30 check IDs — contains the complete check catalog, station weights, gating cap rules, and tool-specific failure signatures across Claude Code, Codex, and Cursor.

### 2. Station 1 — Intent: Single Source, Tight Budget, Scoped Rules

**Core concept:** One concise canonical brief (`AGENTS.md`, target ≤ 150 lines) owns project-wide commands and invariants; tool adapters stay paper-thin; directory-specific rules load only when matching paths are touched.

**Why it works:** Verbose instruction files padded with generic advice ("write clean code", "follow best practices") measurably lower agent task success and raise token cost by over 20%. Parallel `AGENTS.md` and `CLAUDE.md` files drift the first time anyone updates a command in only one file.

**Key insights:**
- Codex, Cursor, and GitHub Copilot read root `AGENTS.md` directly. Claude Code loads it via a 1-line `CLAUDE.md` containing a bare `@AGENTS.md` line — never wrap `@AGENTS.md` in backticks or a code fence, or Claude Code treats it as inert text.
- Codex silently truncates project docs past `project_doc_max_bytes` (32 KiB default); keep root `AGENTS.md` crisp and push domain rules down into `.claude/rules/*.md` (with `paths:` YAML frontmatter) and `.cursor/rules/*.mdc` (with `globs:` comma-separated string; plain `.md` files in `.cursor/rules/` are ignored).
- Extract repeatable workflows into skills (`.claude/skills/` or `.agents/skills/`) and commit real standards/spec artifacts (`TESTING.md`, `CODING_STANDARDS.md`, ADRs, PR/issue templates).

### 3. Station 2 — Harness: Permissions, Hooks, MCP & Secret Hygiene

**Core concept:** Move critical boundaries from polite prompt requests into versioned tool configuration, deterministic hooks, clean MCP declarations, and secret ignore/scanning rules.

**Key insights:**
- **Permissions:** Commit `.claude/settings.json` with explicit `permissions.allow` for read-only and verify commands and `permissions.deny` for deploy/production scripts. In `.codex/config.toml`, use `approval_policy = "on-request"` and `sandbox_mode = "workspace-write"` — flag `approval_policy = "untrusted"` as a critical startup error (retired in Codex 0.149.0) and never commit `bypassPermissions`.
- **Hooks:** Wire fast formatting/linting/targeted verification via `.claude/settings.json` hooks, `.cursor/hooks.json`, or `lefthook`/`.husky`. Every Claude Code `Stop` hook MUST inspect `stop_hook_active` from stdin JSON and exit 0 when true so a red suite stops cleanly instead of looping.
- **MCP hygiene:** Claude Code reads root `.mcp.json`, never `.claude/mcp.json`. Flag archived or non-existent npm servers (`@modelcontextprotocol/server-postgres`, `-sqlite`, `-mysql`, `-slack`, `-git`, `-jira`, `-puppeteer`, `-github`), deprecated `/sse` endpoints (migrate to Streamable HTTP `type: "http"`), missing `type: "stdio"` in `.cursor/mcp.json`, and hardcoded `Authorization: Bearer` tokens or API keys (always use `${VAR}` / `${env:VAR}`).
- **Secret hygiene:** Verify `.gitignore` covers `.env`, `.env.local`, `*.pem`, `*.key` (and `.dev.vars` for Cloudflare Workers), commit `.env.example`, scan tracked config/scripts for leaked credentials, and run `gitleaks` or `trufflehog` in CI.

### 4. Station 3 — Loop & Station 4 — Graph: Fast Proof and Parallel Isolation

**Core concept:** Give agents a single fast, reproducible local verification loop (Station 3) and collision-free checkout/port/state isolation when running multiple agents in parallel (Station 4).

**Key insights:**
- Every Level 3–4 loop needs a machine-checkable stop condition: strict static types (`strict: true` in `tsconfig.json`, `pyright`/`mypy`, or native Go/Rust), fast deterministic formatter/linter (`oxlint`, `Biome`, `dprint`, `Ruff`, `golangci-lint`), committed lockfile, pinned runtime version (`.node-version`, `.python-version`, `rust-toolchain.toml`), and exact verify commands mirrored identically in `AGENTS.md` and CI.
- Parallel agents in one working tree overwrite each other's edits and collide on port 3000 or a shared local database. Provide a git worktree helper (plus `.worktreeinclude` for untracked local config), parameterized port env vars, and ephemeral local state (Miniflare, SQLite, Testcontainers, `os.tmpdir()`).
- Document module boundaries (`ARCHITECTURE.md` or a "Read before you touch" table in `AGENTS.md`) and separate planner/builder/reviewer roles under `.claude/agents/` or a `loops.yaml` register before running unattended tasks.

### 5. Station 5 — Verification & Station 6 — Release: Oracles You Can Trust

**Core concept:** Deterministic checks decide whether a change is safe; AI code reviewers advise; the agent must never be able to quietly edit its own grading rubric.

**Why it works:** An agent optimizing for "exit code 0" will occasionally skip a failing test, loosen a type check with `@ts-ignore`, or assert `expect(true).toBe(true)`. Without oracle protection and PR evidence bundles, throughput rises while stability collapses.

**Key insights:**
- **Test quality scan:** Reject `.only()`, empty test bodies, constant-to-constant tautologies (`expect(true).toBe(true)`), mock-echo assertions, and `@ts-ignore` / `eslint-disable` sprawl. Pin observable behavior against hand-computed expected values.
- **Protect the oracle:** Add `.github/CODEOWNERS` covering `tests/`, `.github/`, `AGENTS.md`, and lint/type configs, enable required Code Owner review on protected branches, and fail automated factory branches that modify protected oracle paths.
- **Evidence-driven release:** Run lint, typecheck, and tests on `pull_request` in CI, gate deploy jobs behind verification (`needs: [verify]`), require an evidence checklist in `.github/pull_request_template.md` (commands run, outputs, escalation paths touched, rollback notes), automate patch/minor dependency bumps (Renovate/Dependabot), and wire runtime observability (Sentry, OpenTelemetry, structured logging, healthchecks).

### 6. Execute the Audit & Safe Remediation Protocol

**Core concept:** Audit read-only first, fix blockers in cap-clearing order (secrets & broken configs → CI & verify loop → single-source intent → oracle protection → parallel isolation), and never clobber existing team conventions.

**Protocol:**
1. **Run the scan** (`npx @wondelai/harness-audit --format json` or manual 6-station inspection) plus a qualitative read of `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, and 2–3 real test files.
2. **Present the scored audit** in the fixed format below, highlighting active level caps before individual warnings.
3. **Remediate safely** (only after user confirmation or when explicitly asked to fix):
   - Read every existing instruction/config file end to end and merge surgically — never blindly overwrite.
   - Never touch `~/.claude`, `~/.codex`, `~/.cursor`, `~/.gitconfig`, or live production resources.
   - Verify every new or modified command by executing it in the repo.
4. **Close with the verification ledger:** Re-run `npx @wondelai/harness-audit` and the repo's own verify commands, then print a `Claim | Command | Exit Code & Output` table.

ALWAYS output standalone audits in this format:

```markdown
# Harness Audit: [repo-name]
**Overall Score:** XX/100   **Autonomy Level:** Level X ([Short Name])   **Quick Diagnostic:** N/10
**Uncapped Level:** Level Y (caps: [none | list triggered cap IDs])
**Detected Stack:** [languages, frameworks, package manager, layout]

## Station Scores
| # | Station | Score | Pass / Warn / Fail | Top Blocker |
| --- | --- | --- | --- | --- |

## Blocking & High-Priority Findings
| # | Check ID | Status | Evidence (file / line / metric) | Concrete Fix |
| --- | --- | --- | --- | --- |

## Qualitative Notes (Instructions, Tests, Architecture)
- [2–4 concrete observations from reading the actual files]

## Ordered Remediation Plan
1. [Clear Level caps first, then unlock the next rung]
```

See [references/remediation-workflow.md](references/remediation-workflow.md) when executing fixes or guiding a team up a rung — contains exact safe-merge templates, verified Claude Code / Codex / Cursor configs, `CODEOWNERS` & PR evidence templates, and the full claims-to-output ledger protocol.

## Common Mistakes

| Mistake | Why It Fails | Fix |
| --- | --- | --- |
| Copying project rules into both `AGENTS.md` and `CLAUDE.md` | Rules drift on the first edit; tools silently follow contradictory commands | Keep one `AGENTS.md` (≤ 150 lines) and a thin `CLAUDE.md` with bare `@AGENTS.md` |
| Wrapping `` `@AGENTS.md` `` in backticks in `CLAUDE.md` | Claude Code treats backticked `@` references as plain text and never loads the brief | Put `@AGENTS.md` alone on an unquoted line |
| Leaving retired `approval_policy = "untrusted"` in `.codex/config.toml` | Removed in Codex 0.149.0; Codex fails to start | Replace with `approval_policy = "on-request"` and `sandbox_mode = "workspace-write"` |
| Pasting stale MCP server lists (`server-postgres`, `-sqlite`, `-git`, `/sse`) | Servers fail on startup or don't exist on npm; `/sse` breaks across clients | Use the official MCP Registry (`registry.modelcontextprotocol.io`), Streamable HTTP, and `${VAR}` credentials |
| Writing a Claude `Stop` hook without checking `stop_hook_active` | Failing tests trap the agent in an infinite blocking loop | Read stdin JSON and `exit 0` immediately when `stop_hook_active` is `true` |
| Raising autonomy before protecting tests and CI | Agents weaken assertions or skip tests to hit green exit codes | Add `.github/CODEOWNERS` on `tests/` and `.github/`, scan for `.only()`/tautologies, and require CI on PRs |
| Judging maturity from `AGENTS.md` alone | Beautiful docs with zero CI or leaked secrets produce false Level 4 claims | Enforce honest gating caps and verify every command by running it |

## Quick Diagnostic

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

## About the Source

This skill adapts the open **AI Developer Toolkit** methodology (6 Software Factory Stations × Autonomy Ladder Levels 0–5) and pairs with the MIT-licensed [`@wondelai/harness-audit`](https://github.com/wondelai/harness-audit) CLI published by Wondel.ai and [developertoolkit.ai](https://developertoolkit.ai/en/ladder/). The Autonomy Ladder's six levels originate from Dan Shapiro's *"The Five Levels: From Spicy Autocomplete to the Dark Factory"* (January 2026); the 6-station architecture, gating caps, and cross-tool verification rules are maintained by Michal Jaskolski / Wondel.ai under the MIT License.

## Further Reading

- [The Autonomy Ladder (Level 0–5)](https://developertoolkit.ai/en/ladder/) and [One Map: Ladder × Lifecycle × Six Stations](https://developertoolkit.ai/en/ladder/one-map/) — Developer Toolkit open canon
- [Agent-Ready Codebase](https://developertoolkit.ai/en/workflows/harness/agent-ready-codebase/) · [Permissions & Sandboxing](https://developertoolkit.ai/en/workflows/harness/permissions-and-sandboxing/) · [Protect the Oracle](https://developertoolkit.ai/en/workflows/test/protect-the-oracle/) · [Evidence Bundle](https://developertoolkit.ai/en/workflows/ship/evidence-bundle/)
- [`@wondelai/harness-audit` CLI](https://github.com/wondelai/harness-audit) — run `npx @wondelai/harness-audit` locally or in CI
- [Dan Shapiro — The Five Levels: From Spicy Autocomplete to the Dark Factory](https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/)
- [The AI Engineering Handbook & Role Books (Developer, Tech Lead, CTO)](https://developertoolkit.ai/en/books/)
- [*"Working Effectively with Legacy Code"*](https://www.amazon.com/Working-Effectively-Legacy-Michael-Feathers/dp/0131177052?tag=wondelai00-20) by Michael Feathers — characterization tests and seams for building trustworthy test oracles


<!-- ============================================================ -->
<!-- FILE: references/remediation-workflow.md -->

# Harness Remediation Workflow & Verified Tool Patterns

Use this reference when turning an audit report into concrete, verified repository changes — whether moving a bare Level 0 repository to Level 2 or clearing the Level 3 review ceiling to reach Level 4–5.

---

## 1. Non-Negotiable Safety Rules During Remediation

Apply these six rules on every harness upgrade, whether executed interactively or from a generated `HARNESS-FIX-PROMPT.md`:

1. **Read before merging — never clobber existing team rules.** If `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.codex/config.toml`, or `.github/workflows/*` already exist, read the entire file first. Preserve project-specific invariants, custom deny rules, and domain warnings while removing duplication and filler.
2. **Stay strictly inside the repository.** Never modify `~/.claude`, `~/.codex`, `~/.cursor`, `~/.gitconfig`, machine-wide caches, or live cloud/production environments (production databases, worker secrets, remote deploys, live webhooks).
3. **Never write an unverified command.** Before putting any install, lint, typecheck, test, or build command into `AGENTS.md`, a hook, or CI, execute it in the repository and observe its exit code. If a command fails on `main`, report the broken baseline rather than silently documenting a broken stop condition.
4. **Never soften the oracle to get green.** Do not add `.skip()`, `.only()`, `@ts-ignore`, `@ts-nocheck`, `eslint-disable`, or constant tautologies (`expect(true).toBe(true)`) to pass `verification.test-quality-scan` or CI.
5. **Respect context budgets.** Keep root `AGENTS.md` under 150 lines (ideally 50–120 lines). Move file-type or directory-specific guidance into path-scoped rules or local `README.md` pointers.
6. **Do not copy rotting MCP server catalogs.** Point developers to the official MCP Registry (`https://registry.modelcontextprotocol.io/`) and official vendor docs. Always interpolate secrets via `${VAR}` / `${env:VAR}` and verify every configured package exists before committing.

---

## 2. Remediation Sequence: Clear Caps Before Polishing

Fix findings in strict leverage order rather than alphabetically:

### Phase A — Clear Critical Security & Config Caps (Unlocks Level 2 → 3)
1. **Rotate and purge hardcoded credentials** flagged by `harness.secret-hygiene` or `harness.mcp-hygiene`. Update `.gitignore` (`.env`, `.env.local`, `*.pem`, `*.key`, plus `.dev.vars` for Cloudflare Workers) and add `.env.example` with empty or obviously synthetic placeholders.
2. **Fix broken tool configs** flagged by `harness.permissions-policy` and `harness.hooks`:
   - Remove retired Codex `approval_policy = "untrusted"` → replace with `approval_policy = "on-request"`.
   - Remove `bypassPermissions` or `--dangerously-skip-permissions` from repo-level settings.
   - Add `stop_hook_active` loop guard to any Claude Code `Stop` hook.
   - Remove archived/non-existent npm MCP servers (`@modelcontextprotocol/server-postgres`, `-sqlite`, `-mysql`, `-slack`, `-git`, `-jira`, `-puppeteer`, `-github`), move `.claude/mcp.json` to root `.mcp.json`, replace deprecated `/sse` with `type: "http"`, and add `type: "stdio"` to `.cursor/mcp.json` stdio entries.

### Phase B — Establish Canonical Intent & Fast Verify Loop (Unlocks Level 1 → 3)
1. **Consolidate instructions into one `AGENTS.md`** (≤ 150 lines) containing:
   - One-paragraph stack summary and repository shape.
   - Exact verified commands (`install`, `typecheck`, `lint`, `test`, `build`).
   - Non-obvious runtime invariants (things that pass typecheck but fail at runtime).
   - Shared/production resource boundaries ("never run remote deploy or prod DB migrations locally").
   - Short "Read before you touch" pointer table for high-risk subdirectories.
2. **Add a 1-line `CLAUDE.md`** containing bare `@AGENTS.md` (no backticks, no code fence).
3. **Wire unified verify scripts and CI on `pull_request`:** Ensure the exact commands in `AGENTS.md` run inside `.github/workflows/ci.yml` (or `.gitlab-ci.yml`) from a committed lockfile and pinned runtime version (`.node-version`, `.python-version`, `rust-toolchain.toml`, or `mise.toml`).
4. **Move noisy directory rules out of root `AGENTS.md`** into `.claude/rules/*.md` (with `paths:` YAML frontmatter) and `.cursor/rules/*.mdc` (with `globs:` comma-separated frontmatter).

### Phase C — Protect the Oracle & Move to Evidence Review (Unlocks Level 3 → 4)
1. **Clean up test anti-patterns:** Remove every `.only()`, delete empty test stubs, replace tautological assertions with behavioral assertions against hand-computed expected values, and pay down `@ts-ignore` / `eslint-disable` clusters.
2. **Add `.github/CODEOWNERS`** protecting `tests/`, `.github/`, `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.codex/`, `.cursor/`, and lint/type config files — and note for the repository admin to turn on **Require review from Code Owners** in GitHub branch protection / rulesets (a `CODEOWNERS` file alone only requests review).
3. **Add `.github/pull_request_template.md`** requiring a verification evidence table (exact commands + exit codes), a checklist confirming no tests/oracles were weakened, explicit flags for high/critical risk paths (auth, money, schema migrations, secrets, CI/tests), and rollback notes.
4. **Add an advisory PR review layer** (`.cursor/BUGBOT.md`, `.coderabbit.yaml`, or `anthropics/claude-code-action` / `openai/codex-action`) alongside deterministic CI gates — deterministic checks decide mergeability; review agents advise.

### Phase D — Parallel Isolation & Bounded Factory Loops (Unlocks Level 4 → 5)
1. **Enable collision-free worktrees:** Add a worktree script (`bin/wt` or `scripts/worktree.sh`) plus `.worktreeinclude` for untracked local config, and parameterize dev/test server ports via `.env.example` / `.wt-env` so parallel checkouts never fight over one port or database.
2. **Gate deploys and automate low-risk loops:** Separate `verify` and `deploy` jobs in CI (`needs: [verify]`), deny local deploy commands in `.claude/settings.json`, and configure Renovate or Dependabot as the first Level 4–5 loop candidate (small blast radius, minutes-to-surface in CI, revertible in one commit).
3. **Version agent topology and fitness functions:** Commit specialized read-only reviewer or verifier specs under `.claude/agents/`, track recurring loops in `loops.yaml`, and codify architectural budgets (bundle size, dependency boundaries, Lighthouse/SEO, coverage/mutation gates).

---

## 3. Verified Cross-Tool Configuration Snippets

Every key, path, and behavior below has been verified against current Claude Code, OpenAI Codex, and Cursor behavior so remediation never introduces hallucinated config keys.

### Single-Source Instructions (`AGENTS.md` + `CLAUDE.md`)

`CLAUDE.md` (1 line — bare `@AGENTS.md`, never wrapped in backticks):

```markdown
@AGENTS.md
```

Path-scoped Claude Code rule (`.claude/rules/testing.md` — `paths:` ensures it loads only when reading/editing matching files):

```markdown
---
paths:
  - "**/*.test.*"
  - "**/*.spec.*"
  - "tests/**"
---

# Testing Invariants

- Pin observable behavior against hand-computed expected values; delete tautological tests on sight.
- Never commit `.only()` or weaken assertions to satisfy a failing run.
- Keep unit tests deterministic and isolated from shared network or database state.
```

Path-scoped Cursor rule (`.cursor/rules/testing.mdc` — must end in `.mdc`, `globs` is one comma-separated string):

```markdown
---
description: Testing discipline and oracle protection for automated suites
globs: "**/*.test.*,**/*.spec.*,tests/**"
alwaysApply: false
---

# Testing Invariants

- Pin observable behavior against hand-computed expected values; never write tautologies.
- Never commit `.only()` or weaken assertions to satisfy a failing run.
```

### Hardened `.claude/settings.json` (Allow/Deny + Safe Guarded Stop Hook)

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run typecheck)",
      "Bash(npm run lint)",
      "Bash(npm test)",
      "Bash(npm run build)",
      "Bash(git status *)",
      "Bash(git diff *)",
      "Bash(git log *)"
    ],
    "deny": [
      "Bash(npm run deploy)",
      "Bash(npm run deploy:*)",
      "Bash(wrangler deploy*)",
      "Bash(npm publish*)"
    ]
  },
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "sh -c 'INPUT=$(cat); echo \"$INPUT\" | grep -q \"\\\"stop_hook_active\\\":true\" && exit 0; git diff --quiet && exit 0; npm test 2>&1 | tail -n 60 >&2; exit ${PIPESTATUS:-$?}'",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

Why the Stop hook is written this way:
- **Checks `stop_hook_active` first:** Prevents infinite blocking loops when the suite stays red after a retry.
- **Skips when working tree is clean:** A Stop hook fires after every turn, including a Q&A response that edited no files.
- **Sends bounded stderr on failure:** Returning exit code 2 (or wrapping failure into exit 2) shows the tail of the failure output directly to the model so it can fix the root cause instead of guessing. Always test the exact shell snippet on your target shell (POSIX `sh` / `bash`) before committing.

### Valid `.codex/config.toml`

```toml
# Valid values: "on-request", "never" (isolated CI only), or a [granular] table.
# NEVER use "untrusted" — retired in Codex 0.149.0 and rejected at startup.
approval_policy = "on-request"
sandbox_mode = "workspace-write"
```

### Clean MCP Configs (`.mcp.json` for Claude Code, `.cursor/mcp.json` for Cursor)

Root `.mcp.json` (Claude Code — NOT `.claude/mcp.json`):

```json
{
  "mcpServers": {
    "docs": {
      "type": "http",
      "url": "https://your-vendor.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DOCS_MCP_TOKEN}"
      }
    }
  }
}
```

`.cursor/mcp.json` (Cursor — explicit `type: "stdio"` on stdio servers, `${env:VAR}` for env interpolation):

```json
{
  "mcpServers": {
    "shadcn": {
      "type": "stdio",
      "command": "npx",
      "args": ["shadcn@latest", "mcp"]
    }
  }
}
```

### Oracle Protection (`.github/CODEOWNERS`) & Evidence PR Template

`.github/CODEOWNERS`:

```text
# Protect the verification oracle and agent harness from silent weakening
/tests/                  @your-org/platform-leads
/.github/                @your-org/platform-leads
/AGENTS.md               @your-org/platform-leads
/CLAUDE.md               @your-org/platform-leads
/.claude/                @your-org/platform-leads
/.codex/                 @your-org/platform-leads
/.cursor/                @your-org/platform-leads
/tsconfig.json           @your-org/platform-leads
```

`.github/pull_request_template.md`:

```markdown
## Summary
- What changed and why:

## Verification Evidence
| Check | Command | Exit Code / Result |
| --- | --- | --- |
| Typecheck | `...` | 0 |
| Lint | `...` | 0 |
| Tests | `...` | 0 (N passed) |
| Build | `...` | 0 |

## Risk & Escalation Check
- [ ] No existing tests, lint rules, or type checks were weakened or skipped
- [ ] High/Critical paths touched? (auth, payments, schema migrations, secrets, tests, CI — if yes, request code-owner line-by-line review)
- [ ] Rollback notes (required for stateful/migration changes):
```

---

## 4. Required Verification Ledger Protocol

Every harness remediation ends with proof, never prose assurances. After applying changes:

1. Re-run `npx @wondelai/harness-audit` (or your manual checklist) and record the **Score before → after** and **Autonomy Level before → after**.
2. Run every verification command documented in `AGENTS.md` (`typecheck`, `lint`, `test`, `build`) and confirm exit code `0`.
3. Verify `git status` and `git diff --stat` to ensure no stray secrets, temporary artifacts, or unintended edits remain.
4. Present the final ledger:

```markdown
## Verification Ledger
**Harness Audit:** 54/100 (Level 2) → 86/100 (Level 4)

| Claim / Check Fixed | Command Executed | Exit Code & Observed Output |
| --- | --- | --- |
| `intent.single-source` | `npx @wondelai/harness-audit --format json` | `0 — status: pass (AGENTS.md 88 lines, CLAUDE.md 1 line @AGENTS.md)` |
| `harness.permissions-policy` | `npx @wondelai/harness-audit --format json` | `0 — status: pass (on-request + workspace-write)` |
| Local verification loop | `npm run typecheck && npm run lint && npm test` | `0 — 48 passed, 0 lint errors, 0 type errors` |
```

Any claim without an executed command and observed output in this table is treated as unverified and must be marked `TODO(verify)` rather than declared done.


<!-- ============================================================ -->
<!-- FILE: references/stations-and-checks.md -->

# Six Factory Stations, 30 Checks & Autonomy Ladder Scoring

This reference documents the complete inspection rubric behind `@wondelai/harness-audit` and the `harness-audit` skill. Use it when running an audit manually (without shell access to `npx`), when interpreting a specific check ID in a JSON/HTML report, or when explaining why a repository's Autonomy Level was capped.

---

## 1. The Three Axes and Why Stations Matter

Most team debates about "AI maturity" stall because people mix three different units:

1. **Maturity (Autonomy Ladder, Level 0–5)** — *Who reads what before a change merges?* Measured **per loop** (a repeatable class of change such as dependency bumps, bug fixes, or feature work in a service), never averaged into a vanity number like "Level 3.4".
2. **Risk Class (`low`, `medium`, `high`, `critical`)** — *How costly is a wrong answer on this specific diff?* Risk class caps what any loop may do. Authentication, money movement, schema migrations, secrets, tests, and CI workflows stay human-read even when a repository supports Level 4 or Level 5 loops elsewhere.
3. **Capability (Six Factory Stations)** — *What concrete machinery exists in the repository to steer, constrain, verify, and ship agent work?* This is what `harness-audit` measures deterministically on disk.

| # | Station | Weight | Decision It Owns | Symptom When Missing |
| --- | --- | --- | --- | --- |
| 1 | **Intent** (`intent`) | 20% | What the agent knows before it starts | Plausible code solving the wrong problem or violating local conventions |
| 2 | **Harness** (`harness`) | 18% | What the agent may run, read, and reach | Constant approval friction, broken MCP startups, or leaked secrets / prod touches |
| 3 | **Loop** (`loop`) | 18% | How fast the agent verifies and when it stops | Runs that finish by declaring victory without proof, or burn retries on env drift |
| 4 | **Graph** (`graph`) | 10% | How multiple agents run without colliding | Parallel runs overwriting files, fighting over port 3000, or corrupting local DBs |
| 5 | **Verification** (`verification`) | 20% | What counts as proof the agent cannot fake | Green builds built on `.skip()`, `@ts-ignore`, or tests the agent softened |
| 6 | **Release** (`release`) | 14% | How verified work leaves the repository safely | Review queues choking on diffs nobody can explain a week after merge |

---

## 2. Complete Catalog of the 30 Deterministic Checks

Each check evaluates observable files on disk and assigns one of four statuses:

- `pass` (100% of check weight) — artifact present and free of known failure modes.
- `warn` (50% of check weight) — partially present or carrying non-critical friction.
- `fail` (0% of check weight) — missing critical foundation or active defect found.
- `info` (excluded from station denominator) — neutral observation when a check does not apply to the repository's shape (for example, zero MCP files or a pure CLI library without browser E2E).

### Station 1 — Intent (`intent`, 20% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `intent.instructions-file` | 30 | `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*.mdc`, `.claude/rules/*.md`, `.github/copilot-instructions.md`, `.cursorrules`, `.cursor/rules/*.md` | **Pass** when a supported canonical file exists with no undocumented `.cursorrules` or ignored `.cursor/rules/*.md`. **Warn** if legacy/ignored files coexist. **Fail** if none exist. |
| `intent.single-source` | 20 | Relationship between `AGENTS.md` and `CLAUDE.md` | **Pass** with a single `AGENTS.md`, OR `AGENTS.md` + thin `CLAUDE.md` (≤ 45 lines) containing a bare `@AGENTS.md` line outside backticks and code fences. **Fail** on policy-by-duplication (`CLAUDE.md` > 35 lines without bare `@AGENTS.md`) or backticked `` `@AGENTS.md` `` (which Claude Code silently ignores). **Warn** if only `CLAUDE.md` exists (invisible to Codex/Cursor). |
| `intent.instruction-budget` | 20 | Line count, byte size, and filler phrases in root brief | **Pass** at 5–150 lines, ≤ 32 KiB, and ≤ 1 filler phrase. **Warn** at 151–350 lines or ≥ 2 generic boilerplate hits ("write clean code", "follow best practices", "ensure high quality"). **Fail** at > 350 lines, < 5 lines, or > 32 KiB (Codex's default `project_doc_max_bytes` truncation boundary). |
| `intent.scoped-rules` | 15 | `.claude/rules/*.md` (`paths:` frontmatter), `.cursor/rules/*.mdc` (`globs:`), nested `*/AGENTS.md` | **Pass** when path-scoped rules exist and `.claude/rules/*.md` carry `paths:`. **Warn** in monorepos or ≥ 40-source-file repos with none, or when all `.claude/rules/*.md` omit `paths:` (loading unconditionally on every turn). **Info** in small single repos. |
| `intent.skills-and-specs` | 15 | Project skills (`{.claude,.agents,.cursor}/skills/*/SKILL.md`), PR/issue templates, and spec/standards docs (`TESTING.md`, `CODING_STANDARDS.md`, `DESIGN.md`, `ARCHITECTURE.md`, `docs/adr/`, `docs/specs/`) | **Pass** when ≥ 2 of the 3 categories exist. **Warn** when 1 exists. **Fail** when 0 exist. |

### Station 2 — Harness (`harness`, 18% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `harness.permissions-policy` | 25 | `.claude/settings.json` (`permissions.allow`, `permissions.deny`, `defaultMode`, `sandbox`), `.codex/config.toml` (`approval_policy`, `sandbox_mode`, `default_permissions`), `.cursor/cli.json` | **Critical Fail** if `.codex/config.toml` sets retired `approval_policy = "untrusted"` (removed in Codex 0.149.0 — fails at startup), or if repo config enables `bypassPermissions` / `--dangerously-skip-permissions` / `dangerously-bypass-approvals-and-sandbox`. **Pass** when versioned allow + deny or sandbox/Codex policy exists cleanly. **Warn** if allow-only with no deny/sandbox. **Fail** if no policy exists. |
| `harness.hooks` | 20 | `.claude/settings.json` `hooks`, `.cursor/hooks.json`, `.husky/`, `lefthook.yml`, `.pre-commit-config.yaml`, `.githooks/` | **Fail** if a Claude Code `Stop` hook does not check `stop_hook_active` (inline or in its referenced script), risking an infinite blocking loop on failing suites. **Pass** if valid agent hooks or git hooks exist. **Warn** if neither exists. |
| `harness.mcp-hygiene` | 20 | `.mcp.json`, `.cursor/mcp.json`, `.codex/config.toml` `[mcp_servers.*]`, and misplaced `.claude/mcp.json` | **Info** when no project MCP configs exist (zero false positives). **Critical Fail** if any config references archived/non-existent npm packages (`@modelcontextprotocol/server-postgres`, `-sqlite`, `-mysql`, `-slack`, `-git`, `-jira`, `-puppeteer`, `-github`) or embeds hardcoded `Authorization: Bearer` tokens or plaintext secrets in `env`/`headers`. **Warn** for deprecated `/sse` endpoints (prefer Streamable HTTP `type: "http"`), misplaced `.claude/mcp.json`, or `.cursor/mcp.json` stdio entries missing `type: "stdio"`. **Pass** if clean. |
| `harness.secret-hygiene` | 20 | `.gitignore` patterns, `.env.example`/`.dev.vars.example`, tracked config/script credential scan, CI secret scanner (`gitleaks`, `trufflehog`, `secretlint`) | **Critical Fail** if tracked config/script files contain real-looking API keys, tokens, or private keys (`sk-ant-`, `sk-proj-`, `ghp_`, `github_pat_`, `AKIA...`, `xox...`, `polar_oat_`, `polar_whs_`, `re_...`, `BEGIN PRIVATE KEY`). **Fail** if `.gitignore` omits `.env` (or `.dev.vars` in Cloudflare repos). **Warn** if `.env.local` or `*.pem`/`*.key` are omitted. **Pass** when covered and clean. |
| `harness.sandbox-readiness` | 15 | `.devcontainer/`, `Dockerfile`/`docker-compose*`, `flake.nix`/`shell.nix`, tool sandbox config, production/shared-resource boundary notes in root brief | **Pass** when ≥ 2 signals exist (e.g., container/tool sandbox plus explicit production boundary rules). **Warn** when 1 exists. **Fail** when 0 exist. |

### Station 3 — Loop (`loop`, 18% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `loop.stack-detection` | 10 | Standard manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`, `build.gradle*`, `Gemfile`, `composer.json`, `*.csproj`) | **Pass** when stack and package manager are deterministically detectable; **Warn** otherwise. |
| `loop.single-command-verify` | 30 | Scripts/targets (`check`, `verify`, `ci`, `test`, `lint`, `typecheck`, `build`) in `package.json`, `Makefile`, `justfile`, and whether `AGENTS.md`/`CLAUDE.md` documents runnable verify commands | **Pass** when a unified `check`/`verify` command (or `test` + `lint`/`typecheck` + `build`) exists and is documented in the root brief. **Warn** if partial or undocumented in the brief. **Fail** if missing. |
| `loop.static-types` | 25 | `tsconfig.json` (`strict: true` or strict `extends`), Python `mypy`/`pyright`/`basedpyright`/`ty`, PHPStan/Psalm, Sorbet/Steep, native Go/Rust/Java/Kotlin/C#/Swift | **Pass** on strict typechecking or statically typed native languages. **Warn** on non-strict `tsconfig.json` or untyped Python/PHP/Ruby. **Fail** on untyped JS without TypeScript. **Info** when no app language is present. |
| `loop.formatter-linter` | 20 | `Biome`, `oxlint`, `dprint`, `ESLint`, `Prettier`, `vite-plus`, `Ruff`, `Black`, `golangci-lint`, `rustfmt`/`clippy`, `RuboCop`, `gofmt`/`go vet` | **Pass** when deterministic formatting/linting is configured. **Fail** when absent. |
| `loop.lockfile-reproducibility` | 15 | Committed lockfile (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `bun.lock`, `uv.lock`, `poetry.lock`, `Cargo.lock`, `go.sum`, etc.) AND runtime pin (`.node-version`, `.nvmrc`, `engines.node`, `.python-version`, `rust-toolchain.toml`, `.tool-versions`, `mise.toml`, `go.mod`) | **Pass** when both lockfile and runtime pin exist. **Warn** when only one exists. **Fail** when neither exists. |

### Station 4 — Graph (`graph`, 10% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `graph.worktree-isolation` | 35 | Worktree scripts (`bin/wt`, `scripts/wt*`), `.worktreeinclude`, package scripts, or worktree guidance in root brief | **Pass** with committed worktree tooling/config. **Warn** if only prose-documented. **Fail** if absent. |
| `graph.port-and-state-isolation` | 35 | Configurable `PORT` variables in `.env.example`/`.wt-env` and ephemeral local state (Miniflare, Docker, SQLite, Testcontainers, `tmpdir`) | **Pass** when ports and/or ephemeral state are isolated. **Info** for pure CLI/libraries without dev server ports. **Warn** for web/API apps with hardcoded shared ports/state. |
| `graph.subagent-definitions` | 20 | `.claude/agents/*.md`, `.cursor/agents/*.md`, `.codex/agents/*.md`, `.factory/`, `loops.yaml`, `docs/agents/` | **Pass** when versioned agent/loop specs exist. **Warn** if only agent workflow docs exist. **Info** otherwise (optional below Level 4). |
| `graph.workspace-boundaries` | 10 | `pnpm-workspace.yaml`, `package.json` `workspaces`, `Cargo.toml` `[workspace]`, `turbo.json`, `nx.json`, `go.work`, `ARCHITECTURE.md`, or module boundary table in `AGENTS.md` | **Pass** when explicit boundaries exist. **Fail** in a monorepo without them. **Warn** in a single repo without them. |

### Station 5 — Verification (`verification`, 20% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `verification.unit-tests` | 25 | Test file count vs source file count across JS/TS, Python, Go, Rust, Java, Ruby, PHP, C# conventions | **Pass** at ≥ 3 test files with ≥ 12% ratio (or ≥ 15 test files, or ≥ 2 tests in tiny ≤ 10-file repos). **Warn** if minimal (1–2 files). **Fail** if 0 test files. |
| `verification.e2e-tests` | 15 | Playwright, Cypress, Cloudflare Workers Vitest pool, Supertest/httpx, `e2e/` or `integration/` suites | **Pass** when present. **Warn** on web/API frameworks without any E2E/runtime contract suite. **Info** on pure libraries/CLIs. |
| `verification.oracle-protection` | 20 | `CODEOWNERS` covering `tests/`, `.github/`, or rule files; `.claude/settings.json` edit deny rules on tests/CI; CI protected-path guards | **Pass** when tests or CI paths are explicitly protected. **Warn** if `CODEOWNERS` exists but does not cover tests/CI. **Fail** when unprotected. |
| `verification.test-quality-scan` | 20 | Static scan of up to 150 test files and 250 source files for `.only()`, excessive `.skip()`, empty test blocks, constant-to-constant tautologies (`expect(true).toBe(true)`, `assert True`), and `@ts-ignore`/`@ts-nocheck`/`eslint-disable` sprawl | **Fail** on zero tests, any `.only()`, any constant tautology, ≥ 2 empty test blocks, or ≥ 15 `@ts-ignore`/`@ts-nocheck` directives. **Warn** on ≥ 5 skipped tests, 1 empty test, ≥ 5 `@ts-ignore`, or suppression density > 35%. **Pass** when clean. |
| `verification.automated-pr-review` | 10 | `.cursor/BUGBOT.md`, `.coderabbit.yaml`, `claude-code-action` / `codex-action` review workflows, Danger/reviewdog | **Pass** when configured; **Warn** when absent. |
| `verification.fitness-functions` | 10 | Lighthouse CI, `dependency-cruiser`, `size-limit`, Stryker mutation config, coverage thresholds, SEO/link/budget audit scripts | **Pass** when ≥ 1 automated fitness function exists; **Warn** when none exist. |

### Station 6 — Release (`release`, 14% of overall score)

| Check ID | Weight | What It Inspects | Pass / Warn / Fail Criteria |
| --- | --- | --- | --- |
| `release.ci-pipeline` | 35 | `.github/workflows/*.yml`, `.gitlab-ci.yml`, `.circleci/config.yml`, Azure/Buildkite/Jenkins checking PR trigger + tests + lint/typecheck | **Pass** when CI runs on `pull_request`/`merge_request` with tests AND lint or typecheck. **Warn** when partial (e.g., push-only or missing tests). **Fail** when absent. |
| `release.evidence-pr-template` | 20 | `.github/pull_request_template.md` / `PULL_REQUEST_TEMPLATE/*.md` / GitLab MR templates for checklist + verification/evidence/risk terms | **Pass** with both checklist items and verification/risk prompts. **Warn** if template exists without checklist/evidence cues. **Fail** if missing. |
| `release.dependency-automation` | 15 | `renovate.json`, `.renovaterc*`, `.github/dependabot.yml` | **Pass** when configured; **Warn** when absent. |
| `release.observability-and-safety` | 15 | Sentry, OpenTelemetry, PostHog, Pino/Winston/structlog, Drizzle/Prisma/Alembic `migrations/`, healthcheck endpoints, `CHANGELOG.md` | **Pass** when present. **Warn** on deployed apps without telemetry or migration discipline. **Info** on small libraries/CLIs. |
| `release.deploy-safety` | 15 | Deploy workflows gated with `needs:` / `environment:` / branch condition, and/or `.claude/settings.json` denying local agent deploy/prod commands | **Pass** when deploy workflows are gated or local deploys are denied. **Warn** when an ungated deploy workflow exists. **Info** when no deploy workflow exists. |

---

## 3. Scoring Math and Honest Gating Caps

1. **Per-station score (0–100):** `round((sum(pass weights) + 0.5 * sum(warn weights)) / sum(non-info weights) * 100)`.
2. **Overall score (0–100):** Weighted average of the 6 stations (`0.20*Intent + 0.18*Harness + 0.18*Loop + 0.10*Graph + 0.20*Verification + 0.14*Release`).
3. **Raw Autonomy Level:** `<25 → L0`, `25–44 → L1`, `45–62 → L2`, `63–77 → L3`, `78–89 → L4`, `90–100 → L5`.
4. **Gating Caps (applied after raw level, always reported explicitly):**
   - **Cap to L1:** `intent.instructions-file === fail` AND `loop.single-command-verify === fail`.
   - **Cap to L2 (verification/CI):** `verification.unit-tests === fail` OR `release.ci-pipeline === fail`.
   - **Cap to L2 (harness security/config):** Hardcoded secret found (`harness.secret-hygiene` or `harness.mcp-hygiene`) OR critical permission error (retired Codex `approval_policy = "untrusted"` or `bypassPermissions`).
   - **Cap to L3:** `verification.score < 70` OR `loop.score < 70` OR `release.ci-pipeline !== pass` OR `verification.test-quality-scan === fail`.
   - **Cap to L4:** `verification.oracle-protection !== pass` OR `graph.score < 70` OR `harness.score < 75` OR `verification.score < 85` OR `release.score < 80`.

---

## 4. Qualitative Audit Pass (What Static Checks Cannot See)

After the 30 deterministic checks, inspect three qualitative dimensions that require engineering judgment (this is what `--deep` automates or what you perform directly during a skill-driven audit):

1. **Instruction contradiction & staleness:** Read `AGENTS.md` alongside `package.json`/`Makefile` and CI workflows. Do documented commands still exist and match CI? Are there stale references to removed directories, old package managers, or retired flags?
2. **Real test strength vs mock theater:** Open 2–3 representative test files. Do tests call real business logic and pin hand-computed outputs, or do they mock the module under test and assert that the mock was called with the arguments the test just constructed? Would breaking an `if` condition or off-by-one boundary actually make a test go red?
3. **Architectural legibility:** Can a fresh agent locate the entry points, data layer, auth boundary, and side-effecting boundaries in under three file reads? If critical runtime constraints (like Cloudflare D1 rejecting `Date` bindings or generated files overwritten on build) live only in Slack or tribal memory, record them as missing invariants for `AGENTS.md` or scoped rules.

---

## 5. Org & Workflow Dimensions Invisible on Disk

A clean repository does not guarantee clean delivery if the team process breaks around it. When auditing for a Tech Lead or CTO (or running `--interview --role dev|lead|cto`), evaluate seven organizational dimensions:

1. **Daily adoption consistency:** Shared team harness vs isolated personal prompts.
2. **PR review queue health:** Evidence-bundle review for low/medium risk vs drowning in line-by-line diffs or rubber-stamping.
3. **Spec-first discipline:** Acceptance criteria and stop conditions committed before generation vs one-line prompts.
4. **Paired metrics (throughput + stability):** Tracking AI spend/velocity alongside change failure rate, revert rate, and review wait (guarding against DORA/Faros acceleration whiplash).
5. **Incident-to-harness feedback loop:** Every agent-caused bug adds a regression test, lint rule, or harness constraint.
6. **Senior/Staff ownership:** Senior engineers designing invariants and oracles instead of burning out cleaning up unchecked diffs.
7. **Enforced risk boundaries:** Explicit escalation rules for auth, payments, migrations, secrets, and CI/tests backed by `CODEOWNERS` and branch protection.
