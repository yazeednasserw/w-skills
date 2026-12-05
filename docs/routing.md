<!-- مولّد من product-agency-checker/references/routing.md بالأمر scripts/build_docs.py: عدّل المصدر لا هذه النسخة -->
# تشكيل اللجنة: أي المهارات تفحص ماذا

اختر من 5 إلى 8 مهارات افتراضيًا. الأسماء هنا هي الـslug كما في [`diagnostics/`](../product-agency-checker/references/diagnostics/). «إضافات» تُضم حين يمسّها الموضوع أو يطلبها المستخدم.

| نوع الموضوع | اللجنة الافتراضية | إضافات عند الحاجة |
|---|---|---|
| فكرة أو مشروع لم يُبنَ | [`mom-test`](skills/mom-test.md)، [`jobs-to-be-done`](skills/jobs-to-be-done.md)، [`lean-startup`](skills/lean-startup.md)، [`obviously-awesome`](skills/obviously-awesome.md)، [`good-strategy-bad-strategy`](skills/good-strategy-bad-strategy.md)، [`hundred-million-offers`](skills/hundred-million-offers.md) | [`blue-ocean-strategy`](skills/blue-ocean-strategy.md)، [`crossing-the-chasm`](skills/crossing-the-chasm.md)، [`cold-start-problem`](skills/cold-start-problem.md)، [`monetizing-innovation`](skills/monetizing-innovation.md)، [`inspired-product`](skills/inspired-product.md) |
| منتج قائم (منصة أو SaaS) | [`jobs-to-be-done`](skills/jobs-to-be-done.md)، [`inspired-product`](skills/inspired-product.md)، [`continuous-discovery`](skills/continuous-discovery.md)، [`lean-analytics`](skills/lean-analytics.md)، [`improve-retention`](skills/improve-retention.md)، [`ux-heuristics`](skills/ux-heuristics.md) | [`hooked-ux`](skills/hooked-ux.md)، [`monetizing-innovation`](skills/monetizing-innovation.md)، [`crossing-the-chasm`](skills/crossing-the-chasm.md)، [`37signals-way`](skills/37signals-way.md) |
| موقع أو صفحة هبوط | [`storybrand-messaging`](skills/storybrand-messaging.md)، [`made-to-stick`](skills/made-to-stick.md)، [`ux-heuristics`](skills/ux-heuristics.md)، [`refactoring-ui`](skills/refactoring-ui.md)، [`web-typography`](skills/web-typography.md)، [`top-design`](skills/top-design.md)، [`cro-methodology`](skills/cro-methodology.md)، [`steve-jobs-design-review`](skills/steve-jobs-design-review.md) | [`one-page-marketing`](skills/one-page-marketing.md)، [`scorecard-marketing`](skills/scorecard-marketing.md)، [`high-perf-browser`](skills/high-perf-browser.md)، [`contagious`](skills/contagious.md) |
| تطبيق جوال أو شاشة | [`ux-heuristics`](skills/ux-heuristics.md)، [`design-everyday-things`](skills/design-everyday-things.md)، [`refactoring-ui`](skills/refactoring-ui.md)، [`microinteractions`](skills/microinteractions.md)، [`ios-hig-design`](skills/ios-hig-design.md)، [`steve-jobs-design-review`](skills/steve-jobs-design-review.md) | [`hooked-ux`](skills/hooked-ux.md)، [`improve-retention`](skills/improve-retention.md)، [`web-typography`](skills/web-typography.md) |
| خدمة حكومية رقمية (مثل قوى) | [`ux-heuristics`](skills/ux-heuristics.md)، [`design-everyday-things`](skills/design-everyday-things.md)، [`jobs-to-be-done`](skills/jobs-to-be-done.md)، [`refactoring-ui`](skills/refactoring-ui.md)، [`web-typography`](skills/web-typography.md)، [`microinteractions`](skills/microinteractions.md)، [`steve-jobs-design-review`](skills/steve-jobs-design-review.md) + **عدسة كود المنصات** | [`made-to-stick`](skills/made-to-stick.md) (وضوح المحتوى)، [`continuous-discovery`](skills/continuous-discovery.md)، [`lean-ux`](skills/lean-ux.md) |
| فريق أو عملية تصميم | [`lean-ux`](skills/lean-ux.md)، [`design-sprint`](skills/design-sprint.md)، [`continuous-discovery`](skills/continuous-discovery.md)، [`high-output-management`](skills/high-output-management.md)، [`team-topologies`](skills/team-topologies.md)، [`drive-motivation`](skills/drive-motivation.md) | [`traction-eos`](skills/traction-eos.md)، [`37signals-way`](skills/37signals-way.md) |
| كود أو معمارية | [`clean-code`](skills/clean-code.md)، [`software-design-philosophy`](skills/software-design-philosophy.md)، [`refactoring-patterns`](skills/refactoring-patterns.md)، [`clean-architecture`](skills/clean-architecture.md)، [`release-it`](skills/release-it.md)، [`pragmatic-programmer`](skills/pragmatic-programmer.md) | [`domain-driven-design`](skills/domain-driven-design.md)، [`ddia-systems`](skills/ddia-systems.md)، [`system-design`](skills/system-design.md)، [`high-perf-browser`](skills/high-perf-browser.md)، [`working-with-legacy-code`](skills/working-with-legacy-code.md)، [`technical-documentation`](skills/technical-documentation.md)، [`harness-audit`](skills/harness-audit.md) |
| تسويق أو مبيعات | [`one-page-marketing`](skills/one-page-marketing.md)، [`storybrand-messaging`](skills/storybrand-messaging.md)، [`made-to-stick`](skills/made-to-stick.md)، [`influence-psychology`](skills/influence-psychology.md)، [`hundred-million-offers`](skills/hundred-million-offers.md)، [`predictable-revenue`](skills/predictable-revenue.md) | [`contagious`](skills/contagious.md)، [`scorecard-marketing`](skills/scorecard-marketing.md)، [`negotiation`](skills/negotiation.md) |

## قواعد الاختيار

- ابدأ من الصف الأقرب، ثم احذف ما لا دليل عليه في الموضوع: لا تحكم على الكود دون كود، ولا على التحويل دون صفحة.
- «كل المهارات» أو اسم حزمة (مثل `ux-design`): نفّذ كما طُلب، وابدأ التقرير بجدول الدرجات وحده ثم التفاصيل.
- إن طلب المستخدم إنشاء شيء أو تحسينه أو تنميته، استعن بترتيب المسار المناسب في [المسارات](README.md#المسارات-الموجهة-14).

## عدسة كود المنصات (DGA) عبر NDS-vanilla

تُفعَّل في قسم تجربة المستخدم حين:
- يقول المستخدم «كود المنصات» أو «DGA» أو «vanilla» أو «NDS» أو «حكومي»، أو
- يكون الموضوع منصة حكومية سعودية (نطاق ينتهي بـ gov.sa، أو جهة حكومية، أو خدمة مثل قوى).

حين تُفعَّل: اقرأ [`dga-lens.md`](dga-lens.md)، وأضفها عضوًا في اللجنة بدرجتها الخاصة، واكتب إصلاحات الواجهة بمكونات NDS-vanilla وقوالبه بدل الوصف العام.

## ربط تقريبي بمحاور مؤشر نضج التجربة الرقمية (للخدمات الحكومية)

ربط اجتهادي يساعد على ترتيب الأولوية، وليس من وثائق الهيئة.

| المهارة أو العدسة | المحور الأقرب في المؤشر |
|---|---|
| [`ux-heuristics`](skills/ux-heuristics.md)، [`design-everyday-things`](skills/design-everyday-things.md) | تجربة المستخدم: قابلية الاستخدام |
| [`refactoring-ui`](skills/refactoring-ui.md)، [`web-typography`](skills/web-typography.md)، [`made-to-stick`](skills/made-to-stick.md) | رضا المستفيد: جودة المعلومات والمحتوى، وسهولة الاستخدام |
| [`microinteractions`](skills/microinteractions.md) | رضا المستفيد: سهولة وقابلية الاستخدام |
| [`jobs-to-be-done`](skills/jobs-to-be-done.md)، [`continuous-discovery`](skills/continuous-discovery.md) | التقنيات والأدوات: تصميم الرحلات الرقمية؛ رضا المستفيد: مشاركة المستفيد |
| [`lean-analytics`](skills/lean-analytics.md) | التقنيات والأدوات: تحليل وتمثيل البيانات |
| عدسة كود المنصات: الوصول، واتجاه اللغة، والتجاوب | تجربة المستخدم: إمكانية الوصول، والإتاحة والتوافقية |
| عدسة كود المنصات: أداة رأي المستفيد | رضا المستفيد: مشاركة المستفيد |


[← فهرس الوثائق](README.md)
