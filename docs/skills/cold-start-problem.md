# مشكلة البداية الباردة · The Cold Start Problem

`cold-start-problem` · الحزمة: الاستراتيجية والنمو · 8 بنود فحص · wondelai/skills v1.2.0 · MIT

> تأثيرات الشبكة عند أندرو تشين: الشبكة الذرية الأولى، ونقطة التحول، وسرعة الإفلات، والسقف، والخندق. يحكم على المنتجات التي تزيد قيمتها بعدد مستخدميها.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** فكرة أو مشروع لم يُبنَ
- **في المسارات الموجهة:** [نمِّ مشروعًا تجاريًا](../journeys/grow-business.md) (المرحلة 7)
- وتُستدعى دائمًا بالاسم: «مرّره على `cold-start-problem`».

**وصف المهارة كما في المصدر:**

> Start and scale networked products using Andrew Chen's "The Cold Start Problem" framework for network effects. Use when the user mentions "network effects", "chicken and egg", "cold start", "two-sided marketplace", "atomic network", "hard side", "liquidity", "critical mass", "invite-only launch", "how do I get my first users", or "the marketplace has no buyers or sellers". Also trigger when launching a marketplace, social, or collaboration product that is worthless without other users, deciding launch sequencing and seeding tactics, or diagnosing stalled network growth at scale. Covers the five stages: cold start, tipping point, escape velocity, hitting the ceiling, and the moat. For word-of-mouth virality, see contagious. For habit-driven retention, see hooked-ux.

## المبدأ الأساسي

**Network effects start as a liability, not an asset.** Value lives in connections between users, and on day one there are none — the same force that makes a dense network unstoppable makes an empty one useless. You don't escape by launching to a market; you escape by building one tiny, complete, self-sustaining network at a time, solving its hard side first, then tipping adjacent networks with a repeatable playbook until the market follows.

## كيف تحسب الدرجة

**Goal: 10/10.** Rate launch plans and growth strategies for networked products 0-10 against the principles below. Report the current score and the specific changes needed to reach 10/10.

- **9-10:** Named atomic network with an instrumented magic moment, hard side solved first, repeatable tipping playbook, density/liquidity metrics, explicit ceiling and moat plan
- **7-8:** Clear atomic network and hard-side focus, but tipping tactics are ad hoc or metrics still track totals over density
- **5-6:** Network effects acknowledged, but the launch targets a broad market and both sides are treated equally
- **3-4:** Generic user-acquisition plan; network thinking limited to "add invites and hope it spreads"
- **0-2:** Big-bang launch to everyone at once, vanity signups, no hard-side strategy, no liquidity measures

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع تسمية شبكتك الذرية الأولى (من، وأين، وكم)؟ | Can you name your first atomic network (who, where, how many)? | You're launching to a market, not a network | Constrain by geography, org, or interest until self-sustaining |
| 2 | هل لحظة السحر معرّفة ومقاسة؟ | Is the magic moment defined and instrumented? | You can't tell live networks from dead ones | Define it, measure it per network, gate expansion on it |
| 3 | هل تعرف الطرف الأصعب في شبكتك ولماذا يبقى؟ | Do you know who your hard side is and why they stay? | Supply churns and the easy side follows it out | Map money/status/utility motivations; build for them first |
| 4 | هل يقدّم المنتج قيمة لأول مستخدم له؟ | Does the product deliver value to its very first user? | Pure chicken-and-egg with no wedge | Add come-for-the-tool value or flintstone the gap |
| 5 | هل يوجد دليل مكتوب لقلب الشبكة التالية؟ | Is there a written playbook for tipping the next network? | Every launch is an expensive one-off bet | Codify invites, subsidies, and seeding from launch #1 |
| 6 | هل تقيس السيولة (نسبة التلبية، وزمن المطابقة)؟ | Are you measuring liquidity (fill rate, time-to-match)? | Growth optics hide network health | Add per-network density metrics to the core dashboard |
| 7 | هل تعرف أي سقف ستصطدم به أولًا؟ | Do you know which ceiling will hit first? | The stall will arrive as a mystery | Model saturation, CAC creep, and quality decay now |
| 8 | هل يحمي شيء الطرف الأصعب من المنافسين؟ | Is anything defending the hard side from rivals? | Cherry-pickers will peel off your best segments | Deepen hard-side economics and pro tooling |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/cold-start-problem/`](../../sources/w-skills/cold-start-problem/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/cold-start-problem.md`](../../product-agency-checker/references/skills/cold-start-problem.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Launching Atomic Networks](../../sources/w-skills/cold-start-problem/references/atomic-networks.md)
- [Case Studies: Cold Start Principles in Practice](../../sources/w-skills/cold-start-problem/references/case-studies.md)
- [Solving the Hard Side](../../sources/w-skills/cold-start-problem/references/hard-side.md)
- [Escape Velocity, the Ceiling, and the Moat](../../sources/w-skills/cold-start-problem/references/scale-ceiling-moat.md)
- [Tipping Playbooks](../../sources/w-skills/cold-start-problem/references/tipping-playbooks.md)

## مهارات قريبة

- [نموذج الخطّاف](hooked-ux.md) (`hooked-ux`)

## عن المؤلف

**Andrew Chen** is a general partner at Andreessen Horowitz, where he invests in consumer technology, and previously led the rider growth team at Uber. His long-running essay series on growth, metrics, and network effects — read across the tech industry — became the foundation for *The Cold Start Problem*.

## المصدر

- الأصل: [wondelai/skills/cold-start-problem](https://github.com/wondelai/skills/tree/main/cold-start-problem) · الفورك: [yazeednasserw/w-skills/cold-start-problem](https://github.com/yazeednasserw/w-skills/tree/main/cold-start-problem)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
