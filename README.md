# Product Agency Checker

<p dir="rtl">قائد لجنة <b>w-skills</b>: تعطيه منتجًا أو فكرة أو موقعًا أو مشروعًا، فيختار اللجنة المناسبة من 52 خبيرًا، ويمرر الموضوع على كل خبير ببنود فحصه، ويعطي درجة من 10 لكل خبير بأدلة، ثم حكمًا واحدًا وخطة تحسين مرتبة. وللعمل الحكومي السعودي عدسة كود المنصات عبر NDS-vanilla.</p>

## المحتوى

| المسار | ما فيه |
|---|---|
| `product-agency-checker/SKILL.md` | تعليمات القائد: الاستلام، تشكيل اللجنة، التمرير على الخبراء، الحكم، المخرجات |
| `product-agency-checker/references/roster.md` | الخبراء الـ52 بحزمهم |
| `product-agency-checker/references/routing.md` | أي لجنة لأي موضوع، ومتى تُفعَّل عدسة كود المنصات، والربط بمؤشر نضج التجربة الرقمية |
| `product-agency-checker/references/diagnostics/` | معادلة الدرجة وبنود الفحص لكل خبير، مستخرجة من w-skills |
| `product-agency-checker/references/dga-lens.md` | عدسة كود المنصات: 10 بنود، وإصلاحات بمكونات NDS-vanilla |
| `product-agency-checker/references/nds/` | نسخة من قواعد NDS IQ للبناء على كود المنصات |
| `product-agency-checker/references/journeys.md` | مسارات «أنشئ، حسّن، نمِّ» من حزمة metaskills |
| `product-agency-checker/references/bosla-export.md` | تصدير النتيجة إلى منصة «بوصلة التحسين» |
| `scripts/build_references.py` | يعيد توليد `roster` و`diagnostics` و`journeys` من نسخة w-skills |

## التثبيت

- **Claude (التطبيق):** حمّل ملف `product-agency-checker.skill` من صفحة الإصدارات وارفعه في إعدادات المهارات إن كانت جهتك تسمح بذلك.
- **Claude Code:** انسخ مجلد `product-agency-checker/` إلى `~/.claude/skills/` (لكل المشاريع) أو `.claude/skills/` داخل مشروع.

## الاستخدام

```
مرّر بوابة قوى على المهارات: https://www.qiwa.sa
افحص فكرة: تطبيق يرتب مواعيد الصيانة لأصحاب المنشآت الصغيرة
افحص هذه الشاشة بعدسة كود المنصات (مع لقطة)
قيّم فريق التصميم عندنا: نعمل بدورات أسبوعين، والطلبات تصل عبر نموذج...
```

## التحديث

1. حدّث فورك w-skills من الأصل، ثم: `python3 scripts/build_references.py ../w-skills product-agency-checker`
2. لعدسة كود المنصات: حدّث فورك NDS-vanilla وانسخ `_includes/NDS-IQ.md` إلى `product-agency-checker/references/nds/` بالاسم الجديد لإصداره.
3. سجّل التغيير في `CHANGELOG.md`، وابنِ ملف المهارة: `cd product-agency-checker/.. && zip -r product-agency-checker.skill product-agency-checker`

## المصادر والتراخيص

- بنود الفحص ومعادلات الدرجة من [wondelai/skills](https://github.com/wondelai/skills) عبر الفورك [yazeednasserw/w-skills](https://github.com/yazeednasserw/w-skills)، برخصة MIT (`product-agency-checker/LICENSE-wondelai.txt`).
- قواعد NDS IQ ومراجع المكونات من [NDS-vanilla](https://github.com/mazin-musleh/NDS-vanilla) عبر الفورك [yazeednasserw/NDS-vanilla](https://github.com/yazeednasserw/NDS-vanilla)، برخصة MIT. NDS-vanilla مستقل وغير تابع لهيئة الحكومة الرقمية، وعدسة كود المنصات فحص مسبق وليست شهادة الهيئة.
