# التصميم المتوّج · Top-Design: Award-Winning Digital Experiences

`top-design` · الحزمة: تصميم تجربة المستخدم · 12 بنود فحص · wondelai/skills v1.6.0 · MIT

> معايير مواقع الجوائز (Awwwards وFWA): طباعة جريئة، وحركة مقصودة، وتخطيط يكسر القالب بوعي، وتفاصيل مصقولة. يرفع سقف الجودة البصرية، ويُوازن مع قابلية الاستخدام في الخدمات الحكومية.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** موقع أو صفحة هبوط
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 4)
- وتُستدعى دائمًا بالاسم: «مرّره على `top-design`».

**وصف المهارة كما في المصدر:**

> Create award-winning, immersive web experiences at the level of Awwwards-featured agencies. Use when the user mentions "Awwwards quality", "make my site stunning", "scroll animations", "parallax storytelling", "cinematic web design", "portfolio site", or "brand experience". Also trigger when elevating a standard landing page into a memorable digital experience. Covers dramatic typography, purposeful motion, scroll-based composition, and performance-optimized animation. For foundational UI, see refactoring-ui. For type selection, see web-typography.

## المبدأ الأساسي

**Every pixel is intentional -- nothing default, nothing accidental.** The agencies you are emulating -- Locomotive, Studio Freight, AREA 17, Active Theory, Hello Monday -- share a common DNA: typography IS the design, motion creates emotion, white space is a weapon, and performance is non-negotiable (60fps or nothing).

**The foundation:** The gap between 8/10 and 10/10 is not skill -- it is intention. An 8/10 has good typography and smooth animations; a 10/10 has typography that makes you gasp and animations that tell stories. Every decision must answer: "Does this serve the experience, or is it just filling space?"

## كيف تحسب الدرجة

**Goal: 10/10.** Rate any digital experience 0-10 using the rubric below -- a 10/10 would be featured on Awwwards. Always state the current score and the specific improvements needed to reach 10/10.

### Scoring Rubric

| Score | Level | Description |
|-------|-------|-------------|
| **0-2** | Amateur | Default fonts, no hierarchy, generic layout, template feel |
| **3-4** | Basic | Decent typography, some hierarchy, but forgettable |
| **5-6** | Competent | Good fundamentals, clean execution, but lacks soul |
| **7-8** | Professional | Strong typography, intentional motion, clear POV |
| **9** | Exceptional | Signature moments, memorable details, near-flawless craft |
| **10** | World-class | Would win Awwwards SOTD, defines new standards |

### Category Scoring (Each 0-10)

**TYPOGRAPHY (Weight: 25%)**
| Score | Criteria |
|-------|----------|
| 0-3 | System fonts, uniform scale, default tracking |
| 4-6 | Premium fonts, some scale contrast, basic hierarchy |
| 7-8 | Dramatic scale contrast (10:1+), perfect tracking, optical alignment |
| 9-10 | Typography IS the design -- gasping moments, custom/variable fonts, type as architecture |

**VISUAL COMPOSITION (Weight: 25%)**
| Score | Criteria |
|-------|----------|
| 0-3 | Centered everything, equal spacing, rigid grid, no tension |
| 4-6 | Some asymmetry, decent spacing rhythm, basic depth |
| 7-8 | Intentional grid breaks, layered elements, strong negative space |
| 9-10 | Magnetic compositions, unexpected scale shifts, elements that breathe and surprise |

**MOTION & INTERACTION (Weight: 20%)**
| Score | Criteria |
|-------|----------|
| 0-3 | No animation or default/linear motion |
| 4-6 | Basic transitions, some scroll effects |
| 7-8 | Custom easing, orchestrated reveals, purposeful parallax |
| 9-10 | Motion that tells stories, perfectly timed choreography, scroll feels invented |

**COLOR & ATMOSPHERE (Weight: 15%)**
| Score | Criteria |
|-------|----------|
| 0-3 | Random colors, pure black/white, no mood |
| 4-6 | Cohesive palette, some atmosphere |
| 7-8 | Colors feel owned, contextual shifts, intentional contrast |
| 9-10 | Colors feel invented for this project, atmosphere you can feel |

**DETAILS & CRAFT (Weight: 15%)**
| Score | Criteria |
|-------|----------|
| 0-3 | Default cursors, no hover states, generic everything |
| 4-6 | Basic hover states, some custom elements |
| 7-8 | Magnetic buttons, branded selection colors, custom cursor (if user-approved) |
| 9-10 | Every micro-detail considered -- focus states, loading, empty states, scroll indicators |

### Quick Score Formula
```
Total = (Typography x 0.25) + (Composition x 0.25) + (Motion x 0.20) + (Color x 0.15) + (Details x 0.15)
```

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (12)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Score 1 point per row answered "yes", then map the count to the Scoring Rubric band: 11-12 -> 9-10, 8-10 -> 7-8, 5-7 -> 5-6, below 5 -> 0-4. State that score.

| # | البند | Question | If No | Fix (see) |
|---|---|----------|-------|--------|
| 1 | هل تجعل طباعة الواجهة الرئيسية القارئ يتوقف أثناء التمرير؟ | Does the hero typography make someone pause mid-scroll? | Display type not commanding | Pillar 1 -- scale, distinctive typeface, viewport-filling |
| 2 | هل سيلتقط أحد صورة شاشة لأي قسم؟ | Would someone screenshot any section? | No signature moment | Process step 2 -- make one section extraordinary |
| 3 | هل يبقى التصميم مقروءًا حين تضيّق عينيك؟ | Does the design still read when you blur your eyes? | Hierarchy too flat | Bigger headlines, more white space, stronger accents |
| 4 | هل كل منحنيات الحركة مخصصة (لا `ease` ولا `linear`)؟ | Are all easing curves custom (no `ease`/`linear`)? | Motion feels default | Pillar 3 -- custom cubic-bezier |
| 5 | هل في التكوين توتر غير متماثل مقصود؟ | Is there asymmetric tension in the composition? | Layout feels safe | Pillar 2 -- offset, bleed, vary density |
| 6 | هل تبدو الألوان مبتكرة لهذا المشروع تحديدًا؟ | Do the colors feel invented for THIS project? | Generic palette | Pillar 4 -- monochromatic tension, signature, or contextual |
| 7 | هل تحميل الصفحة مُصمَّم كحركة متتابعة؟ | Is the page load choreographed? | Elements pop in at once | Pillar 3 -- staggered reveal sequence |
| 8 | هل يبدو التمرير مخصصًا وله ثقل؟ | Does scroll feel custom and weighted? | Default browser scroll | Pillar 5 -- smooth-scroll library |
| 9 | هل التفاصيل الدقيقة مدروسة (التحديد، والتركيز، والمؤشر)؟ | Are micro-details considered (selection, focus, cursor)? | Default browser behaviors remain | Pillar 7 -- branded selection, designed focus (cursors opt-in) |
| 10 | هل CLS قريب من الصفر وLCP أقل من 2.5 ثانية؟ | Is CLS near zero and LCP under 2.5s? | Performance undermines quality | Pillar 6 -- subset fonts, WebP/AVIF, transform/opacity only |
| 11 | هل تجيب كل حركة عن سؤال «لماذا يتحرك هذا؟» | Does every animation answer "why does this move?" | Decorative motion | Pillar 3 -- cut motion with no narrative or guidance |
| 12 | هل حالات التركيز جميلة ومتاحة معًا؟ | Are focus states both beautiful AND accessible? | One sacrificed for the other | Pillar 7 -- on-brand indicators meeting WCAG visibility |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/top-design/`](../../sources/w-skills/top-design/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/top-design.md`](../../product-agency-checker/references/skills/top-design.md). أقسامه:

- Core Principle
- Scoring
- The Seven Pillars of 10/10 Design
- Design Process
- Implementation Notes
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Animation Patterns Reference](../../sources/w-skills/top-design/references/animation-patterns.md)
- [Case Studies: Agency Technique Analysis](../../sources/w-skills/top-design/references/case-studies.md)
- [Layout Systems Reference](../../sources/w-skills/top-design/references/layout-systems.md)
- [Technical Stack Reference](../../sources/w-skills/top-design/references/technical-stack.md)
- [Typography Reference](../../sources/w-skills/top-design/references/typography.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [الطباعة على الويب](web-typography.md) (`web-typography`)

## عن المؤلف

This skill synthesizes techniques from the world's most awarded digital agencies: **Locomotive** (Montreal -- creators of Locomotive Scroll, masters of monochromatic tension and bold typography), **Studio Freight** (New York -- magnetic interactions and signature palettes), **AREA 17** (New York/Paris -- contextual design systems and editorial layouts), **Active Theory** (Los Angeles -- WebGL and immersive 3D storytelling), and **Hello Monday** (Copenhagen/New York -- playful interactions for Spotify, Adidas, Google). Additional inspiration from Dogstudio, Tonik, Instrument, Resn, and the broader Awwwards, FWA, CSS Design Awards, and Webby winner community.

## المصدر

- الأصل: [wondelai/skills/top-design](https://github.com/wondelai/skills/tree/main/top-design) · الفورك: [yazeednasserw/w-skills/top-design](https://github.com/yazeednasserw/w-skills/tree/main/top-design)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
