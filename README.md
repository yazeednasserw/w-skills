# Product Agency Checker

<p dir="rtl">قائد لجنة <b>w-skills</b>: تعطيه منتجًا أو فكرة أو موقعًا أو مشروعًا، فيختار اللجنة المناسبة من 52 خبيرًا، ويمرر الموضوع على كل خبير ببنود فحصه، ويعطي درجة من 10 لكل خبير بأدلة، ثم حكمًا واحدًا وخطة تحسين مرتبة. وللعمل الحكومي السعودي عدسة كود المنصات عبر NDS-vanilla.</p>

**الوثائق الكاملة بالعربية: [`docs/`](docs/README.md)**: صفحة لكل خبير ولكل مسار، وشرح طريقة العمل والدرجات وتشكيل اللجنة وعدسة كود المنصات.

## ماذا فيه

- **52 خبيرًا** في 9 حزم، لكل خبير معادلة درجة من 10 وبنود فحص سريع (377 بندًا)، وكل بند بصيغته العربية ونصه الأصلي.
- **14 مسارًا موجهًا** («أنشئ، حسّن، نمِّ» للمواقع والتطبيقات والمشاريع التجارية والكود) يرتب الخبراء مرحلة مرحلة.
- **النص الكامل لكل المهارات الـ66** ومراجعها التفصيلية، منسوخة من w-skills كما هي بمجلداتها في `sources/w-skills/`، ولكل مهارة ملف واحد داخل المهارة يرجع إليه القائد حين يحتاج حكمًا دقيقًا.
- **عدسة كود المنصات:** عشرة بنود للمنصات الحكومية، وإصلاحات بمكونات NDS-vanilla وقوالبه، وقواعد NDS IQ للبناء.
- **التصدير إلى «بوصلة التحسين»:** تحويل نتيجة الفحص إلى ملف تستورده المنصة.

## الحزم

| الحزمة | السؤال الذي تجيب عنه | الخبراء |
|---|---|---|
| [استراتيجية المنتج](docs/README.md#استراتيجية-المنتج-product-strategy) | هل نبني الشيء الصحيح لمن يحتاجه، وهل يدفعون مقابله؟ | 5 |
| [تصميم تجربة المستخدم](docs/README.md#تصميم-تجربة-المستخدم-ux-design) | هل يفهم المستخدم الواجهة ويصل لهدفه بلا احتكاك؟ | 11 |
| [التسويق ورفع التحويل](docs/README.md#التسويق-ورفع-التحويل-marketing-cro) | هل تصل الرسالة، وهل يتحول الزائر إلى عميل؟ | 5 |
| [المبيعات والتأثير](docs/README.md#المبيعات-والتأثير-sales-influence) | هل العرض مقنع بصدق، وهل المبيعات قابلة للتكرار؟ | 4 |
| [ابتكار المنتج](docs/README.md#ابتكار-المنتج-product-innovation) | كيف يكتشف الفريق ويبني ويسلّم؟ | 6 |
| [الاستراتيجية والنمو](docs/README.md#الاستراتيجية-والنمو-strategy-growth) | أين نلعب وكيف نفوز؟ | 6 |
| [الفريق والتحفيز](docs/README.md#الفريق-والتحفيز-team-motivation) | هل الفريق مُدار ومحفّز ومنظم؟ | 2 |
| [حرفية الكود](docs/README.md#حرفية-الكود-code-craftsmanship) | هل الكود مقروء ومختبر وسهل التغيير؟ | 8 |
| [معمارية الأنظمة](docs/README.md#معمارية-الأنظمة-systems-architecture) | هل النظام بحجمه الصحيح وسريع ويصمد؟ | 6 |

`design-everyday-things` في حزمتين، فمجموع الأعمدة 53 والخبراء 52.

## بنية المستودع

| المسار | ما فيه |
|---|---|
| [`product-agency-checker/`](product-agency-checker/) | المهارة نفسها، وهي ما يُثبَّت |
| [`product-agency-checker/SKILL.md`](product-agency-checker/SKILL.md) | تعليمات القائد: الاستلام، تشكيل اللجنة، التمرير، الحكم، المخرجات |
| [`product-agency-checker/references/roster.md`](product-agency-checker/references/roster.md) | الخبراء الـ52 بحزمهم |
| [`product-agency-checker/references/routing.md`](product-agency-checker/references/routing.md) | أي لجنة لأي موضوع، ومتى تُفعَّل العدسة، والربط بمؤشر نضج التجربة الرقمية |
| [`product-agency-checker/references/diagnostics/`](product-agency-checker/references/diagnostics/) | معادلة الدرجة وبنود الفحص لكل خبير، بالعربية والأصل |
| [`product-agency-checker/references/skills/`](product-agency-checker/references/skills/) | النص الكامل لكل مهارة ومراجعها في ملف واحد (66 ملفًا)، ليقرأه القائد |
| [`product-agency-checker/references/journeys.md`](product-agency-checker/references/journeys.md) | ترتيب المسارات الموجهة |
| [`product-agency-checker/references/dga-lens.md`](product-agency-checker/references/dga-lens.md) | عدسة كود المنصات |
| [`product-agency-checker/references/nds/`](product-agency-checker/references/nds/) | قواعد NDS IQ للبناء على كود المنصات |
| [`product-agency-checker/references/bosla-export.md`](product-agency-checker/references/bosla-export.md) | التصدير إلى بوصلة التحسين |
| [`sources/w-skills/`](sources/w-skills/) | النص الكامل للمهارات الـ66 بمجلداتها ومراجعها كما في w-skills، دون تعديل |
| [`docs/`](docs/README.md) | الوثائق العربية: صفحة لكل خبير ولكل مسار، وشرح العمل والدرجات |
| [`scripts/`](scripts/) | سكربتات البناء، والأسماء والبنود العربية في `scripts/data/` |

## التثبيت

- **Claude (التطبيق):** ارفع ملف `product-agency-checker.skill` من صفحة الإصدارات في إعدادات المهارات، إن كانت جهتك تسمح بذلك.
- **Claude Code:** انسخ مجلد `product-agency-checker/` إلى `~/.claude/skills/` (لكل المشاريع) أو `.claude/skills/` داخل مشروع.

## الاستخدام

```
مرّر بوابة قوى على المهارات: https://www.qiwa.sa
افحص فكرة: تطبيق يرتب مواعيد الصيانة لأصحاب المنشآت الصغيرة
افحص هذه الشاشة بعدسة كود المنصات (مع لقطة)
قيّم فريق التصميم عندنا: نعمل بدورات أسبوعين، والطلبات تصل عبر نموذج...
مرّرها على ux-heuristics وحده بعمق
حسّن هذا الموقع، وصدّر النتيجة لبوصلة
```

التفاصيل في [كيف يعمل القائد](docs/how-it-works.md).

## التحديث

كل تحديث على القائد يُعمل في هذا المستودع.

1. حدّث فورك w-skills من الأصل، ثم من جذر المستودع:
   ```
   python3 scripts/build_references.py ../w-skills product-agency-checker
   python3 scripts/build_docs.py
   ```
   البناء يتوقف إن أُضيفت مهارة أو بند في المصدر دون صيغته العربية: أضفها في `scripts/data/skills-ar.json` و`scripts/data/checks-ar.json` ثم أعد البناء.
2. لعدسة كود المنصات: حدّث فورك NDS-vanilla، وانسخ `_includes/NDS-IQ.md` إلى `product-agency-checker/references/nds/` باسم إصداره الجديد.
3. سجّل التغيير في [`CHANGELOG.md`](CHANGELOG.md)، ثم ابنِ ملف المهارة:
   ```
   zip -r product-agency-checker.skill product-agency-checker
   ```
   المهارة المحفوظة في Claude تقبل 200 ملف كحد أقصى، والمجلد الآن نحو 130 ملفًا؛ لهذا تبقى النسخ بمجلداتها في `sources/` خارج المهارة.

## المصادر والتراخيص

- المهارات وبنود الفحص ومعادلات الدرجة من [wondelai/skills](https://github.com/wondelai/skills) عبر الفورك [yazeednasserw/w-skills](https://github.com/yazeednasserw/w-skills)، برخصة MIT ([`LICENSE-wondelai.txt`](product-agency-checker/LICENSE-wondelai.txt)). النصوص في `sources/w-skills/` و`references/skills/` منسوخة دون تعديل.
- قواعد NDS IQ ومراجع المكونات من [NDS-vanilla](https://github.com/mazin-musleh/NDS-vanilla) عبر الفورك [yazeednasserw/NDS-vanilla](https://github.com/yazeednasserw/NDS-vanilla)، برخصة MIT ([`LICENSE-NDS-vanilla.txt`](product-agency-checker/references/nds/LICENSE-NDS-vanilla.txt)). NDS-vanilla مستقل وغير تابع لهيئة الحكومة الرقمية، وعدسة كود المنصات فحص مسبق وليست شهادة الهيئة.
- الصيغ العربية للأسماء والملخصات والبنود ترجمة لهذا المستودع.
