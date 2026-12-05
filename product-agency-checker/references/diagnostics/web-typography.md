# Web Typography (`web-typography`)
الحزمة: تصميم تجربة المستخدم · wondelai/skills v1.5.0 · MIT

**متى تُستخدم:** Select, pair, and implement typefaces for web projects. Use when the user mentions "font pairing", "which typeface", "line height", "responsive typography", "web font loading", "type hierarchy", "variable fonts", "FOUT/FOIT", "typographic scale", or "the text is hard to read". Also trigger when choosing between system fonts and web fonts, optimizing font-loading performance, or designing readable long-form content. Covers readability evaluation, CSS implementation, and performance optimization. For overall UI design systems, see refactoring-ui. For dramatic typographic experiences, see top-design.

**المبدأ الأساسي:** **Typography is the voice of your content.** The typeface you choose sets tone before a single word is read — a legal site shouldn't feel playful; a children's app shouldn't feel corporate. Follow the "clear goblet" principle: typography should be like a crystal-clear wine glass, keeping focus on the wine (content), not the glass (type).

## Scoring
**Goal: 10/10.** Score = number of the 10 Quick Diagnostic rows the implementation satisfies. Bands: **9-10** = body 16px+, measure under 75ch, line-height 1.4+, clear level contrast, font payload under 200KB, fallbacks set, survives 200% zoom; **5-6** = readable but missing measure control, fallbacks, or zoom resilience; **<=3** = sub-16px body, no measure cap, FOIT, or unreadable hierarchy. Always state the current score and the specific diagnostic rows failing.

## Quick Diagnostic (10 بنود)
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
