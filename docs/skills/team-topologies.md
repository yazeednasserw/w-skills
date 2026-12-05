# طبوغرافيا الفرق · Team Topologies

`team-topologies` · الحزمة: معمارية الأنظمة · 8 بنود فحص · wondelai/skills v1.2.0 · MIT

> أربعة أنواع فرق (مسار، ومنصة، وتمكين، ونظام فرعي معقد) وثلاثة أنماط تفاعل، والحمل المعرفي، وقانون كونواي. يحكم على هيكلة الفرق.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** فريق أو عملية تصميم
- **في المسارات الموجهة:** [حسّن مشروعًا تجاريًا](../journeys/improve-business.md) (المرحلة 4)
- وتُستدعى دائمًا بالاسم: «مرّره على `team-topologies`».

**وصف المهارة كما في المصدر:**

> Organize business and technology teams for fast flow using Skelton & Pais's "Team Topologies". Use when the user mentions "team topologies", "Conway's law", "platform team", "stream-aligned team", "team boundaries", "cognitive load", "how should we split teams", "who owns this service", "team dependencies", or "reorg". Also trigger when reorganizing engineering teams, aligning team and service boundaries, splitting a monolith and deciding ownership, reducing cross-team handoffs, or designing an internal platform. Covers the four team types, three interaction modes, the inverse Conway maneuver, and fracture planes. For bounded contexts, see domain-driven-design. For dependency direction in code, see clean-architecture.

## المبدأ الأساسي

**The team is the unit of delivery, and organizations ship their communication structure.** Conway's law guarantees that system architecture mirrors how teams actually communicate, so team boundaries and interactions must be designed as deliberately as the software itself. Size each team's responsibilities to its cognitive load, align most teams to streams of business change, declare how teams interact, and treat the resulting topology as a living architecture decision that optimizes for fast flow.

## كيف تحسب الدرجة

**Goal: 10/10.** Rate org and team designs 0-10 against the principles below. Report the current score and the specific changes needed to reach 10/10.

- **9-10:** Stream-aligned teams own end-to-end slices sized to cognitive load; platform, enabling, and complicated-subsystem teams exist only to reduce that load; interaction modes are explicit and evolve deliberately
- **7-8:** Mostly stream-aligned with a real platform, but some shared ownership, undeclared interaction modes, or one overloaded team
- **5-6:** Team types named but boundaries cut by technology layer; collaboration unbounded; platform adoption mandated
- **3-4:** Component teams everywhere; ticket-driven shared services; every change crosses several teams
- **0-2:** Org ignores Conway's law: project-based staffing churn, "everyone talks to everyone", no notion of cognitive load

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يستطيع كل فريق مسار تسليم تغييره المعتاد دون تسليم لفريق آخر؟ | Can each stream-aligned team deliver its typical change without handoffs? | Flow is blocked by queues between teams | Realign teams to end-to-end slices of business change |
| 2 | هل يمكن تصنيف كل فريق ضمن أحد الأنواع الأربعة؟ | Is every team identifiable as one of the four types? | Ambiguous charters accumulate orphaned work | Classify each team; convert or dissolve the misfits |
| 3 | هل نمط التفاعل معلن لكل فريقين يعتمد أحدهما على الآخر؟ | Is the interaction mode declared for each pair of dependent teams? | Friction from mismatched expectations | Declare collaboration, X-as-a-Service, or facilitating per pair |
| 4 | هل عدد المجالات لكل فريق ضمن حدود الحمل المعرفي؟ | Is each team's domain count within cognitive-load heuristics? | Thrash, shallow ownership, slow delivery | Reassign domains; max one complicated domain per team |
| 5 | هل حدود الخدمات والمستودعات تطابق حدود الفرق؟ | Do service and repo boundaries match team boundaries? | Conway misalignment; shared ownership creeps in | Re-split along fracture planes; one owner per artifact |
| 6 | هل استخدام المنصة اختياري ومقاس بالعبء الذي ترفعه؟ | Is platform adoption optional and measured by load removed? | Mandate is masking a failing platform | Run the platform as a product; track voluntary adoption and DevEx |
| 7 | هل مهام فرق التمكين محددة بزمن ومعايير خروج؟ | Are enabling engagements time-boxed with exit criteria? | Permanent dependency replaces learning | Set end dates and capability-transfer goals up front |
| 8 | هل توجد آلية دورية لاستشعار هيكلة الفرق وتطويرها؟ | Is there a recurring mechanism to sense and evolve the topology? | Design rots as system and market shift | Quarterly review of friction, wait times, and on-call signals |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/team-topologies/`](../../sources/w-skills/team-topologies/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/team-topologies.md`](../../product-agency-checker/references/skills/team-topologies.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Authors

المراجع التفصيلية المرفقة بالمهارة:

- [Case Studies: Team Topologies in Practice](../../sources/w-skills/team-topologies/references/case-studies.md)
- [Assessing and Managing Team Cognitive Load](../../sources/w-skills/team-topologies/references/cognitive-load.md)
- [Fracture Planes: Splitting Software for Team Ownership](../../sources/w-skills/team-topologies/references/fracture-planes.md)
- [The Three Interaction Modes in Practice](../../sources/w-skills/team-topologies/references/interaction-modes.md)
- [The Four Team Types in Depth](../../sources/w-skills/team-topologies/references/team-types.md)

## مهارات قريبة

- [التصميم المبني على المجال](domain-driven-design.md) (`domain-driven-design`)
- [المعمارية النظيفة](clean-architecture.md) (`clean-architecture`)

## المصدر

- الأصل: [wondelai/skills/team-topologies](https://github.com/wondelai/skills/tree/main/team-topologies) · الفورك: [yazeednasserw/w-skills/team-topologies](https://github.com/yazeednasserw/w-skills/tree/main/team-topologies)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
