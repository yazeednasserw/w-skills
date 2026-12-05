# تدقيق بيئة الوكيل · Harness Audit

`harness-audit` · الحزمة: حرفية الكود · 10 بنود فحص · wondelai/skills v1.0.0 · MIT

> يقيّم المستودع من منظور العمل مع وكلاء البرمجة: ملفات التعليمات، والأوامر، والاختبارات، والحواجز. يحكم هل يستطيع وكيل ذكاء اصطناعي العمل فيه بأمان وكفاءة.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- وتُستدعى دائمًا بالاسم: «مرّره على `harness-audit`».

**وصف المهارة كما في المصدر:**

> Audit and harden a repository's AI coding agent harness across the 6 Software Factory Stations (Intent, Harness, Loop, Graph, Verification, Release) and place it on the Autonomy Ladder (Level 0–5). Use when you need to: (1) audit a repo's readiness for Claude Code, Codex, or Cursor using `@wondelai/harness-audit` or manual inspection, (2) diagnose why agents drift, loop, break tests, or stall in PR review, (3) fix duplicated AGENTS.md/CLAUDE.md, broken MCP configs, retired Codex settings, unguarded Stop hooks, or weak test oracles, (4) generate a verified remediation plan or scaffold starter harness files safely, or (5) climb from Level 2 paired prompting to Level 3–4 spec-driven verified loops.

## المبدأ الأساسي

**Autonomy is earned by verification, never granted by prompt optimism.** A repository's maturity on the Autonomy Ladder (Level 0 to Level 5) is capped by its weakest safety gate: polished `AGENTS.md` files cannot compensate for missing CI, hardcoded secrets, broken MCP servers, or tests an agent can silently weaken to go green. Every audit starts with deterministic facts on disk — ideally by running `npx @wondelai/harness-audit` — pairs them with a qualitative inspection of instruction signal-to-noise and test strength, and closes every fix with a command-and-output verification ledger.

Two framing rules govern every audit and remediation:

- **One level per loop, capped by risk class.** Maturity belongs to a repeatable class of change (dependency bumps, bug fixes, feature work), while risk class (`low`, `medium`, `high`, `critical`) caps individual changes. Auth, payments, schema migrations, secrets, tests, and CI remain human-read even in a Level 4–5 repository.
- **Verify every claim against the live repo.** Never invent build commands, flags, or MCP package names from memory. Run every verification command and check every config key before committing it to `AGENTS.md` or CI.

## كيف تحسب الدرجة

**Goal: 10/10.** `score = number of Quick Diagnostic rows passed` (10 rows, 1 point each).

- **9–10:** Production-grade harness (typically Autonomy Level 4–5, subject to zero blocking caps) — maintain through periodic audits and incident feedback loops.
- **7–8:** Solid Level 3 foundation — focus on oracle protection (`CODEOWNERS`), evidence-oriented PR templates, and eliminating review bottlenecks.
- **5–6:** Level 2 paired ceiling — consolidate instructions, harden permissions/hooks/MCP hygiene, and establish a single fast verification loop before scaling agent autonomy.
- **≤4:** Level 0–1 ad-hoc state — establish canonical `AGENTS.md`, deterministic local `typecheck` + `lint` + `test`, and PR-triggered CI before delegating multi-file tasks.

**Hard gating caps (blocking regardless of raw score):** hardcoded credentials or retired/bypassed permission policies cap a repo at **Level 2**; missing CI or tautological/broken tests cap it at **Level 3**; unprotected test/CI oracles cap it at **Level 4**.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (10)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---| --- | --- | --- |
| 1 | هل يوجد موجز جذري واحد معتمد (`AGENTS.md` في 150 سطرًا أو أقل) دون تكرار السياسة في `CLAUDE.md`؟ | Does a single canonical root brief (`AGENTS.md`, ≤ 150 lines) exist without duplicated policy in `CLAUDE.md`? | Agents across tools follow stale or conflicting rules and waste context | Consolidate into `AGENTS.md` and reduce `CLAUDE.md` to bare `@AGENTS.md` |
| 2 | هل قواعد المجالات مقيدة بالمسارات (`.claude/rules/*.md` مع `paths:` أو `.cursor/rules/*.mdc` مع `globs:`)؟ | Are domain-specific rules path-scoped (`.claude/rules/*.md` with `paths:` / `.cursor/rules/*.mdc` with `globs:`)? | Every session pays context overhead for unrelated directories | Split subdirectory invariants into scoped rule files |
| 3 | هل توجد سياسة صلاحيات صالحة ومحفوظة في المستودع (allow/deny في `.claude/settings.json`، و`.codex/config.toml` صالح) دون تجاوزات افتراضية؟ | Is there a versioned, valid permission policy (`.claude/settings.json` allow/deny, valid `.codex/config.toml`) with zero bypass defaults? | Agents either prompt endlessly or can invoke destructive/prod commands | Commit explicit allow/deny rules and remove retired or bypass flags |
| 4 | هل الخطافات (hooks) مضبوطة بشكل حتمي (مع حماية `stop_hook_active` في أي خطاف `Stop` لـClaude)؟ | Are lifecycle or git hooks configured deterministically (with `stop_hook_active` guarded on any Claude `Stop` hook)? | Critical hygiene rules remain advisory suggestions agents can forget | Wire fast pre-commit or agent hooks and guard `Stop` hooks against loops |
| 5 | هل إعدادات MCP نظيفة (`.mcp.json` في الجذر، ولا خوادم npm مؤرشفة، ولا `/sse`، ولا رموز مكتوبة في الكود)، والأسرار مستبعدة ومفحوصة؟ | Are all MCP configs clean (root `.mcp.json`, no archived npm servers, no `/sse`, no hardcoded tokens) and secrets ignored/scanned? | Broken tool startup or credential leaks block safe autonomy | Clean MCP configs, update `.gitignore`, rotate exposed keys, add `gitleaks` |
| 6 | هل يوفر المستودع حلقة تحقق سريعة قابلة للتكرار (أنواع صارمة، ومدقق ومنسق، وملف قفل، وتثبيت نسخة التشغيل) تطابق `AGENTS.md`؟ | Does the repo expose a fast, reproducible verify loop (strict types, linter/formatter, lockfile, runtime pin) matching `AGENTS.md`? | Agents cannot verify their own work reliably before stopping | Add unified `typecheck` + `lint` + `test` + `build` commands and pin lockfile + runtime |
| 7 | هل يعمل وكيلان بالتوازي دون تصادم في الملفات أو المنافذ أو قاعدة البيانات المحلية (worktrees ومنافذ وحالة معزولة)؟ | Can two agents run in parallel without file, port, or local-DB collisions (worktrees + isolated ports/state)? | Multi-agent runs clobber edits and fail on shared ports or DB state | Add worktree tooling/docs, `.env.example` port vars, and ephemeral test state |
| 8 | هل توجد مجموعة اختبارات حقيقية غير شكلية (لا `.only()`، ولا اختبارات فارغة، ولا `expect(true).toBe(true)`، ولا انتشار لـ`@ts-ignore`)؟ | Does a real, non-tautological test suite exist (zero `.only()`, empty tests, `expect(true).toBe(true)`, or `@ts-ignore` sprawl)? | Green test runs provide false confidence and let regressions ship | Delete tautologies, fix `.only()`/skips, pin observable behavior |
| 9 | هل الاختبارات وسير CI وقواعد الوكلاء محمية من الإضعاف الصامت (`CODEOWNERS`، أو قواعد الفروع، أو حارس في CI)؟ | Are tests, CI workflows, and agent rules protected from silent weakening (`CODEOWNERS` / branch rules / CI guard)? | An agent can edit its own oracle to satisfy the stop condition | Add `.github/CODEOWNERS` for `tests/`, `.github/`, and rule files with required review |
| 10 | هل يتحقق CI عند كل طلب دمج من التدقيق والأنواع والاختبارات، مع قالب طلب دمج يطلب الأدلة ونشر مشروط؟ | Does PR-triggered CI verify lint, types, and tests, backed by an evidence-oriented PR template and gated deploys? | Unverified code merges on trust and incidents lack rollback clarity | Add PR CI workflow, `.github/pull_request_template.md`, and `needs:`-gated deploy jobs |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/harness-audit/`](../../sources/w-skills/harness-audit/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/harness-audit.md`](../../product-agency-checker/references/skills/harness-audit.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Station Scores
- Blocking & High-Priority Findings
- Qualitative Notes (Instructions, Tests, Architecture)
- Ordered Remediation Plan
- Common Mistakes
- Quick Diagnostic
- About the Source
- Further Reading

المراجع التفصيلية المرفقة بالمهارة:

- [Harness Remediation Workflow & Verified Tool Patterns](../../sources/w-skills/harness-audit/references/remediation-workflow.md)
- [Six Factory Stations, 30 Checks & Autonomy Ladder Scoring](../../sources/w-skills/harness-audit/references/stations-and-checks.md)

## المصدر

- الأصل: [wondelai/skills/harness-audit](https://github.com/wondelai/skills/tree/main/harness-audit) · الفورك: [yazeednasserw/w-skills/harness-audit](https://github.com/yazeednasserw/w-skills/tree/main/harness-audit)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
