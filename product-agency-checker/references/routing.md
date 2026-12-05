# تشكيل اللجنة: أي المهارات تفحص ماذا

اختر من 5 إلى 8 مهارات افتراضيًا. الأسماء هنا هي الـslug كما في `diagnostics/`. «إضافات» تُضم حين يمسّها الموضوع أو يطلبها المستخدم.

| نوع الموضوع | اللجنة الافتراضية | إضافات عند الحاجة |
|---|---|---|
| فكرة أو مشروع لم يُبنَ | `mom-test`، `jobs-to-be-done`، `lean-startup`، `obviously-awesome`، `good-strategy-bad-strategy`، `hundred-million-offers` | `blue-ocean-strategy`، `crossing-the-chasm`، `cold-start-problem`، `monetizing-innovation`، `inspired-product` |
| منتج قائم (منصة أو SaaS) | `jobs-to-be-done`، `inspired-product`، `continuous-discovery`، `lean-analytics`، `improve-retention`، `ux-heuristics` | `hooked-ux`، `monetizing-innovation`، `crossing-the-chasm`، `37signals-way` |
| موقع أو صفحة هبوط | `storybrand-messaging`، `made-to-stick`، `ux-heuristics`، `refactoring-ui`، `web-typography`، `top-design`، `cro-methodology`، `steve-jobs-design-review` | `one-page-marketing`، `scorecard-marketing`، `high-perf-browser`، `contagious` |
| تطبيق جوال أو شاشة | `ux-heuristics`، `design-everyday-things`، `refactoring-ui`، `microinteractions`، `ios-hig-design`، `steve-jobs-design-review` | `hooked-ux`، `improve-retention`، `web-typography` |
| خدمة حكومية رقمية (مثل قوى) | `ux-heuristics`، `design-everyday-things`، `jobs-to-be-done`، `refactoring-ui`، `web-typography`، `microinteractions`، `steve-jobs-design-review` + **عدسة كود المنصات** | `made-to-stick` (وضوح المحتوى)، `continuous-discovery`، `lean-ux` |
| فريق أو عملية تصميم | `lean-ux`، `design-sprint`، `continuous-discovery`، `high-output-management`، `team-topologies`، `drive-motivation` | `traction-eos`، `37signals-way` |
| كود أو معمارية | `clean-code`، `software-design-philosophy`، `refactoring-patterns`، `clean-architecture`، `release-it`، `pragmatic-programmer` | `domain-driven-design`، `ddia-systems`، `system-design`، `high-perf-browser`، `working-with-legacy-code`، `technical-documentation`، `harness-audit` |
| تسويق أو مبيعات | `one-page-marketing`، `storybrand-messaging`، `made-to-stick`، `influence-psychology`، `hundred-million-offers`، `predictable-revenue` | `contagious`، `scorecard-marketing`، `negotiation` |

## قواعد الاختيار

- ابدأ من الصف الأقرب، ثم احذف ما لا دليل عليه في الموضوع: لا تحكم على الكود دون كود، ولا على التحويل دون صفحة.
- «كل المهارات» أو اسم حزمة (مثل `ux-design`): نفّذ كما طُلب، وابدأ التقرير بجدول الدرجات وحده ثم التفاصيل.
- إن طلب المستخدم إنشاء شيء أو تحسينه أو تنميته، استعن بترتيب المسار المناسب في `journeys.md`.

## عدسة كود المنصات (DGA) عبر NDS-vanilla

تُفعَّل في قسم تجربة المستخدم حين:
- يقول المستخدم «كود المنصات» أو «DGA» أو «vanilla» أو «NDS» أو «حكومي»، أو
- يكون الموضوع منصة حكومية سعودية (نطاق ينتهي بـ gov.sa، أو جهة حكومية، أو خدمة مثل قوى).

حين تُفعَّل: اقرأ `dga-lens.md`، وأضفها عضوًا في اللجنة بدرجتها الخاصة، واكتب إصلاحات الواجهة بمكونات NDS-vanilla وقوالبه بدل الوصف العام.

## ربط تقريبي بمحاور مؤشر نضج التجربة الرقمية (للخدمات الحكومية)

ربط اجتهادي يساعد على ترتيب الأولوية، وليس من وثائق الهيئة.

| المهارة أو العدسة | المحور الأقرب في المؤشر |
|---|---|
| `ux-heuristics`، `design-everyday-things` | تجربة المستخدم: قابلية الاستخدام |
| `refactoring-ui`، `web-typography`، `made-to-stick` | رضا المستفيد: جودة المعلومات والمحتوى، وسهولة الاستخدام |
| `microinteractions` | رضا المستفيد: سهولة وقابلية الاستخدام |
| `jobs-to-be-done`، `continuous-discovery` | التقنيات والأدوات: تصميم الرحلات الرقمية؛ رضا المستفيد: مشاركة المستفيد |
| `lean-analytics` | التقنيات والأدوات: تحليل وتمثيل البيانات |
| عدسة كود المنصات: الوصول، واتجاه اللغة، والتجاوب | تجربة المستخدم: إمكانية الوصول، والإتاحة والتوافقية |
| عدسة كود المنصات: أداة رأي المستفيد | رضا المستفيد: مشاركة المستفيد |
