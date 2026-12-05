# الطباعة على الويب · Web Typography

`web-typography` · الحزمة: تصميم تجربة المستخدم · 10 بنود فحص · wondelai/skills v1.5.0 · MIT

> اختيار الخطوط وإقرانها، وطول السطر والتباعد، والمقياس الطباعي، وتحميل الخطوط وأداؤها. مهم في المحتوى العربي الطويل والنماذج.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** موقع أو صفحة هبوط، خدمة حكومية رقمية (مثل قوى)
- **إضافة عند الحاجة في:** تطبيق جوال أو شاشة
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 5)؛ [حسّن موقعًا](../journeys/improve-website.md) (المرحلة 4)
- وتُستدعى دائمًا بالاسم: «مرّره على `web-typography`».

**وصف المهارة كما في المصدر:**

> Select, pair, and implement typefaces for web projects. Use when the user mentions "font pairing", "which typeface", "line height", "responsive typography", "web font loading", "type hierarchy", "variable fonts", "FOUT/FOIT", "typographic scale", or "the text is hard to read". Also trigger when choosing between system fonts and web fonts, optimizing font-loading performance, or designing readable long-form content. Covers readability evaluation, CSS implementation, and performance optimization. For overall UI design systems, see refactoring-ui. For dramatic typographic experiences, see top-design.

## المبدأ الأساسي

**Typography is the voice of your content.** The typeface you choose sets tone before a single word is read — a legal site shouldn't feel playful; a children's app shouldn't feel corporate. Follow the "clear goblet" principle: typography should be like a crystal-clear wine glass, keeping focus on the wine (content), not the glass (type).

## كيف تحسب الدرجة

**Goal: 10/10.** Score = number of the 10 Quick Diagnostic rows the implementation satisfies. Bands: **9-10** = body 16px+, measure under 75ch, line-height 1.4+, clear level contrast, font payload under 200KB, fallbacks set, survives 200% zoom; **5-6** = readable but missing measure control, fallbacks, or zoom resilience; **<=3** = sub-16px body, no measure cap, FOIT, or unreadable hierarchy. Always state the current score and the specific diagnostic rows failing.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (10)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل نص المتن 16 بكسل أو أكبر؟ | Is body text 16px or larger? | Too small for comfortable reading | At least 16px; prefer 18px for reading-heavy pages |
| 2 | هل طول السطر أقل من 75 حرفًا؟ | Is line length under 75 characters? | Eye loses position on return sweep | `max-width: 65ch` on prose containers |
| 3 | هل ارتفاع السطر في المتن 1.4 أو أكثر؟ | Is line height 1.4+ for body? | Lines feel cramped, reading slows | Increase to 1.5-1.7 |
| 4 | هل التباين واضح بين مستويات النصوص؟ | Is there clear contrast between type levels? | Hierarchy invisible, scanning fails | Increase size or weight differences |
| 5 | هل اختُبر بالمقاسات الفعلية على شاشات حقيقية؟ | Tested at actual sizes on real screens? | Rendering surprises in production | Test every use size on target devices |
| 6 | هل حجم الخطوط الكلي أقل من 200 كيلوبايت؟ | Is total font payload under 200KB? | Slow loading hurts UX and SEO | Subset, WOFF2, consider variable fonts |
| 7 | هل الخطوط البديلة محددة؟ | Are fallback fonts specified? | FOIT leaves blank text | System fallbacks in every font-family |
| 8 | هل تعمل الصفحة بتكبير 200%؟ | Does the page work at 200% zoom? | Accessibility failure for low vision | Fix overflow and truncation at 200% |
| 9 | هل العناوين خالية من الكلمات اليتيمة؟ | Are headings free of orphaned words? | Trailing words look unfinished | `text-wrap: balance` or manual breaks |
| 10 | هل الروابط مميزة بصريًا؟ | Are links visually distinct? | Users can't find interactive elements | Color and/or underline distinction |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/web-typography/`](../../sources/w-skills/web-typography/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/web-typography.md`](../../product-agency-checker/references/skills/web-typography.md). أقسامه:

- Core Principle
- Scoring
- Two Contexts for Type
- Typography Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [CSS Typography Implementation](../../sources/w-skills/web-typography/references/css-implementation.md)
- [Evaluating Typefaces](../../sources/w-skills/web-typography/references/evaluating-typefaces.md)
- [Typeface Pairing Strategies](../../sources/w-skills/web-typography/references/pairing-strategies.md)
- [Responsive Typography](../../sources/w-skills/web-typography/references/responsive-typography.md)
- [Typeface Anatomy & Classification](../../sources/w-skills/web-typography/references/typeface-anatomy.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [التصميم المتوّج](top-design.md) (`top-design`)

## عن المؤلف

**Jason Santa Maria** is a graphic designer and educator who served as Creative Director at Typekit (now Adobe Fonts) and co-founded A Book Apart. He teaches at the School of Visual Arts in New York, and *On Web Typography* distills his bridge between traditional typographic craft and the realities of designing for screens.

## المصدر

- الأصل: [wondelai/skills/web-typography](https://github.com/wondelai/skills/tree/main/web-typography) · الفورك: [yazeednasserw/w-skills/web-typography](https://github.com/yazeednasserw/w-skills/tree/main/web-typography)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
