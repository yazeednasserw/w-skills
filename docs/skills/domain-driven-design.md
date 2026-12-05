# التصميم المبني على المجال · Domain-Driven Design Framework

`domain-driven-design` · الحزمة: حرفية الكود · 7 بنود فحص · wondelai/skills v1.4.0 · MIT

> منهج إيريك إيفانز: اللغة المشتركة، والسياقات المحددة، والكيانات وكائنات القيمة والمجاميع. يحكم هل يعكس الكود منطق العمل بلغته.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- **في المسارات الموجهة:** [أنشئ تطبيقًا](../journeys/create-app.md) (المرحلة 4)؛ [صمّم معمارية الكود](../journeys/design-code-architecture.md) (المرحلة 2)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 8)
- وتُستدعى دائمًا بالاسم: «مرّره على `domain-driven-design`».

**وصف المهارة كما في المصدر:**

> Model software around the business domain using bounded contexts, aggregates, and ubiquitous language. Use when the user mentions "domain modeling", "bounded context", "aggregate root", "ubiquitous language", "anti-corruption layer", "context mapping", "domain events", "strategic design", "the code doesnt match the business", or "how do we split this big system". Also trigger when breaking a monolith into services, defining service boundaries, or aligning code structure with business processes. Covers entities vs value objects, domain events, and context mapping strategies. For architecture layers, see clean-architecture. For complexity, see software-design-philosophy.

## المبدأ الأساسي

**The model is the code; the code is the model.** Software should embody a deep, shared understanding of the business domain. When domain experts and developers speak the same language and that language is directly expressed in the codebase, complexity becomes manageable and the system evolves gracefully as the business changes.

## كيف تحسب الدرجة

**Goal: 10/10.** Score a domain model by awarding **1 point per satisfied row of the Quick Diagnostic** (7 rows) plus up to 3 points for depth: +1 if the Core Domain has a genuinely rich model (not just CRUD), +1 if invariants live inside aggregates rather than in services, +1 if the ubiquitous language is consistent across conversation, code, and tests. Bands: **9-10** = expert-readable names, explicit context boundaries with ACLs, small aggregates, behavior-rich entities, events for cross-aggregate flow, an identified Core Domain; **5-6** = some domain language but leaky boundaries or anemic objects; **<=3** = technical naming, one model for everything, logic scattered in services. Report the score and the specific diagnostic rows failing.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يقرأ خبير المجال أسماء الأصناف ويفهمها؟ | Can a domain expert read your class names and understand them? | Technical jargon hides the model | Rename classes, methods, events to ubiquitous language |
| 2 | هل حدود السياقات محددة صراحة؟ | Are bounded context boundaries explicitly defined? | Models bleed; same term means different things | Draw a context map; define boundaries and translations |
| 3 | هل المجاميع صغيرة (جذر واحد ومجموعة دنيا حوله)؟ | Are aggregates small (one root + minimal cluster)? | Slow loads, concurrency issues | Split aggregates; reference by ID; accept eventual consistency |
| 4 | هل تحمل كائنات المجال سلوكًا لا بيانات فقط؟ | Do domain objects contain behavior, not just data? | Anemic model; logic scattered in services | Move business rules into entities and value objects |
| 5 | هل تُستخدم أحداث المجال للتواصل بين المجاميع؟ | Are domain events used for cross-aggregate communication? | Tight coupling, synchronous chains | Introduce events; let aggregates react asynchronously |
| 6 | هل توجد طبقة مضادة للفساد عند كل تكامل خارجي؟ | Is there an Anti-Corruption Layer at every external integration? | Foreign models pollute your domain | Add a translation layer at each boundary |
| 7 | هل حددت أي مجال فرعي هو الجوهري؟ | Have you identified which subdomain is core? | Best talent spread thin | Classify subdomains; focus deep modeling on the Core Domain |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/domain-driven-design/`](../../sources/w-skills/domain-driven-design/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/domain-driven-design.md`](../../product-agency-checker/references/skills/domain-driven-design.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Bounded Contexts and Context Mapping](../../sources/w-skills/domain-driven-design/references/bounded-contexts.md)
- [Building Blocks: Entities, Value Objects, and Aggregates](../../sources/w-skills/domain-driven-design/references/building-blocks.md)
- [Domain Events](../../sources/w-skills/domain-driven-design/references/domain-events.md)
- [Repositories and Factories](../../sources/w-skills/domain-driven-design/references/repositories-factories.md)
- [Strategic Design and Distillation](../../sources/w-skills/domain-driven-design/references/strategic-design.md)
- [Ubiquitous Language](../../sources/w-skills/domain-driven-design/references/ubiquitous-language.md)

## مهارات قريبة

- [المعمارية النظيفة](clean-architecture.md) (`clean-architecture`)
- [فلسفة تصميم البرمجيات](software-design-philosophy.md) (`software-design-philosophy`)

## عن المؤلف

**Eric Evans** is a software design consultant and the originator of Domain-Driven Design, developed through work on large-scale systems in finance, insurance, and logistics. His 2003 book *Domain-Driven Design: Tackling Complexity in the Heart of Software* is one of the most influential software architecture books ever written, and he continues to evolve DDD through his consultancy, Domain Language.

## المصدر

- الأصل: [wondelai/skills/domain-driven-design](https://github.com/wondelai/skills/tree/main/domain-driven-design) · الفورك: [yazeednasserw/w-skills/domain-driven-design](https://github.com/yazeednasserw/w-skills/tree/main/domain-driven-design)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
