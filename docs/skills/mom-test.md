# اختبار الأم · The Mom Test Framework

`mom-test` · الحزمة: استراتيجية المنتج · 7 بنود فحص · wondelai/skills v1.4.0 · MIT

> يحكم على جودة مقابلات المستفيدين: هل تدور الأسئلة حول حياتهم وسلوكهم الفعلي في الماضي لا حول فكرتك، وهل خرجت المقابلة بالتزامات حقيقية لا بمجاملات.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** فكرة أو مشروع لم يُبنَ
- **في المسارات الموجهة:** [أنشئ مشروعًا تجاريًا](../journeys/create-business.md) (المرحلة 2)
- وتُستدعى دائمًا بالاسم: «مرّره على `mom-test`».

**وصف المهارة كما في المصدر:**

> Talk to customers without leading them using Mom Test rules: discuss their life not your idea, ask about specifics in the past, and talk less. Use when the user mentions "customer interviews", "validate my idea", "users say they want it but dont buy", "leading questions", "The Mom Test", "customer feedback bias", or "interview script". Also trigger when preparing user-research questions, interpreting ambiguous feedback, or designing customer-discovery that avoids false positives. Covers commitment and advancement, avoiding compliments, and extracting signal from noise. For product-market fit, see jobs-to-be-done. For rapid prototype testing, see design-sprint.

## المبدأ الأساسي

**Good customer conversations are about their life, not your idea.** The moment you mention what you're building, people switch from sharing truth to performing politeness. Talk about their problems, their lives, and their existing behavior instead of pitching, and ask about specifics in the past, not hypotheticals about the future. Above all, talk less and listen more.

## كيف تحسب الدرجة

**Goal: 7/7.** Score a conversation (or interview plan) by the seven-row Quick Diagnostic below: **1 point per row that passes.**
- **6-7** = focused on their life and past behavior, concrete facts captured, a real commitment (time/reputation/money) secured, they talked 80%+, and beliefs got updated.
- **4-5** = some past-behavior facts but leaking into hypotheticals, compliments accepted as signal, or ending without an ask.
- **<=3** = a pitch in disguise: leading questions, opinions and fluff, a polite zombie lead, no learning.

Always state the current score out of 7, name the failing diagnostic rows, and give the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل دار الحديث حول حياتهم وسلوكهم الماضي، لا حول فكرتك؟ | Did the conversation focus on their life and past behavior, not your idea? | You ran a pitch, not a Mom Test conversation | Redo with zero mention of your solution |
| 2 | هل حصلت على حقائق ملموسة عما فعلوه فعلًا؟ | Did you get concrete facts about what they've already done? | You collected opinions and hypotheticals | Ask about the last time the problem occurred and what they did |
| 3 | هل قدموا التزامًا (وقتًا، أو سمعة، أو مالًا)؟ | Did they give a commitment (time, reputation, or money)? | Likely a zombie lead -- polite but not interested | Ask for a specific next step: trial, intro, or pre-order |
| 4 | هل كانوا هم من تحدث أغلب الوقت؟ | Did they do most of the talking? | You talked too much and learned too little | Practice silence; let awkward pauses work for you |
| 5 | هل تعلمت شيئًا قد يغير ما تبنيه؟ | Did you learn something that could change what you're building? | You asked safe, confirming questions | Ask the scary questions you've been avoiding |
| 6 | هل حدّثت قناعاتك بناءً على الحديث؟ | Did you update your beliefs based on the conversation? | You're collecting data but not learning | Review notes with the team; update problem/segment/solution beliefs |
| 7 | هل تستطيع تلخيص الحقائق الرئيسية (لا الآراء)؟ | Can you summarize the key facts (not opinions)? | Poor notes, or opinions confused with facts | Separate facts from interpretations immediately after |

See: [references/case-studies.md](../../sources/w-skills/mom-test/references/case-studies.md) when you want to see the rules applied end-to-end -- realistic SaaS, consumer, B2B, and marketplace interviews scored against this diagnostic.

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/mom-test/`](../../sources/w-skills/mom-test/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/mom-test.md`](../../product-agency-checker/references/skills/mom-test.md). أقسامه:

- Core Principle
- Scoring
- Framework Sections
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Avoiding Bad Data: Compliments, Fluff, and Ideas](../../sources/w-skills/mom-test/references/avoiding-bad-data.md)
- [Case Studies: The Mom Test in Action](../../sources/w-skills/mom-test/references/case-studies.md)
- [Commitment and Advancement](../../sources/w-skills/mom-test/references/commitment-advancement.md)
- [Finding Conversations](../../sources/w-skills/mom-test/references/finding-conversations.md)
- [Processing and Learning](../../sources/w-skills/mom-test/references/processing-learning.md)
- [Question Patterns: The Three Rules in Depth](../../sources/w-skills/mom-test/references/question-patterns.md)

## مهارات قريبة

- [المهمة المطلوب إنجازها](jobs-to-be-done.md) (`jobs-to-be-done`)
- [سباق التصميم](design-sprint.md) (`design-sprint`)

## عن المؤلف

**Rob Fitzpatrick** is an entrepreneur and educator who founded multiple venture-backed startups and learned the hard way that most customer conversations produce misleading feedback. *The Mom Test* (2013) distills his evidence-based approach, has been translated into 20+ languages, and is required reading at accelerators including Y Combinator and Techstars. He also wrote *The Workshop Survival Guide* and *Write Useful Books*.

## المصدر

- الأصل: [wondelai/skills/mom-test](https://github.com/wondelai/skills/tree/main/mom-test) · الفورك: [yazeednasserw/w-skills/mom-test](https://github.com/yazeednasserw/w-skills/tree/main/mom-test)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
