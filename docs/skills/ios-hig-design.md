# إرشادات أبل للواجهات · iOS Human Interface Guidelines Design Skill

`ios-hig-design` · الحزمة: تصميم تجربة المستخدم · 6 بنود فحص · wondelai/skills v1.5.1 · MIT

> يحكم على الشاشات بمعايير iOS: التنقل الأصلي، والمكونات، والإيماءات، والنص الديناميكي، والمناطق الآمنة، والوضع الداكن، وإمكانية الوصول.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** تطبيق جوال أو شاشة
- **في المسارات الموجهة:** [أنشئ تطبيقًا](../journeys/create-app.md) (المرحلة 8)
- وتُستدعى دائمًا بالاسم: «مرّره على `ios-hig-design`».

**وصف المهارة كما في المصدر:**

> Design native iOS interfaces following Apple Human Interface Guidelines. Use when the user mentions "iPhone app", "iPad layout", "SwiftUI", "UIKit", "Dynamic Island", "safe areas", "HIG compliance", "SF Symbols", "haptic feedback", "iOS accessibility", "make my app feel native", or "follow Apple design guidelines". Also trigger when building tab bars, navigation stacks, sheets, or modals for iOS, implementing dark mode, or adapting layouts across screen sizes. Covers navigation patterns, accessibility, SF Symbols, and platform conventions. For general UI polish, see refactoring-ui. For affordance design, see design-everyday-things.

## المبدأ الأساسي

Apple's iOS design philosophy rests on three pillars: **clarity** (every element legible and purposeful), **deference** (the interface never overshadows the content it presents), and **depth** (layering, transitions, and realistic motion convey hierarchy and spatial relationships).

**The foundation:** The best iOS apps internalize this philosophy rather than following HIG rules mechanically. Native components, system conventions, and platform consistency aren't constraints---they're the reason iOS users trust and enjoy apps that feel like they belong.

## كيف تحسب الدرجة

**Goal: 10/10.** Score 1 point per satisfied row of the Quick Diagnostic (6 rows), plus up to 4 points for native idiom: +1 semantic colors/text styles throughout (no hardcoded values), +1 system controls over custom reimplementations, +1 standard gestures and meaningful haptics, +1 SF Symbols and correct app-icon shape. Bands: **9-10** = native, accessible, adapts to Dark Mode and Dynamic Type, zero foreign patterns; **5-6** = works but leaks Android idioms or hardcodes color/size; **<=3** = fails safe areas, touch targets, or VoiceOver. Always state the score and the specific improvements needed to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (6)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any iOS interface design:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يحترم التخطيط المناطق الآمنة على كل مقاسات الأجهزة؟ | Does the layout respect safe areas on all device sizes? | Content hidden behind hardware | Audit on iPhone SE and Pro Max; fix insets |
| 2 | هل كل أهداف اللمس 44 × 44 نقطة على الأقل؟ | Are all touch targets at least 44 x 44pt? | Mis-taps and accessibility failures | Increase tap areas; `.frame(minWidth: 44, minHeight: 44)` |
| 3 | هل يعمل التطبيق كاملًا في الوضع الداكن؟ | Does the app work fully in Dark Mode? | Broken/unreadable UI for Dark Mode users | Replace hardcoded colors with semantic system colors |
| 4 | هل يتدرج النص كما يجب مع النص الديناميكي (Dynamic Type)؟ | Does text scale properly with Dynamic Type? | Excludes low-vision users | Use semantic text styles; test at largest setting |
| 5 | هل يستطيع مستخدم VoiceOver إتمام كل مهمة؟ | Can a VoiceOver user complete every task? | App inaccessible to blind users | Add labels, values, hints to all interactive elements |
| 6 | هل أنماط التنقل أصلية في iOS؟ | Are navigation patterns native iOS? | App feels foreign | Replace hamburger menus with tab bars; standard push/modal navigation |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/ios-hig-design/`](../../sources/w-skills/ios-hig-design/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/ios-hig-design.md`](../../product-agency-checker/references/skills/ios-hig-design.md). أقسامه:

- Core Principle
- Scoring
- iOS Design Framework
- Common Mistakes
- Quick Diagnostic
- Beyond Core UI
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [iOS Accessibility](../../sources/w-skills/ios-hig-design/references/accessibility.md)
- [iOS App Icons](../../sources/w-skills/ios-hig-design/references/app-icons.md)
- [iOS Colors & Theming Reference](../../sources/w-skills/ios-hig-design/references/colors-depth.md)
- [iOS UI Components](../../sources/w-skills/ios-hig-design/references/components.md)
- [iOS Gestures & Interactions](../../sources/w-skills/ios-hig-design/references/gestures.md)
- [iOS Keyboard & Input Patterns](../../sources/w-skills/ios-hig-design/references/keyboard-input.md)
- [iOS Navigation Patterns](../../sources/w-skills/ios-hig-design/references/navigation.md)
- [iOS Privacy & Permissions](../../sources/w-skills/ios-hig-design/references/privacy-permissions.md)
- [iOS System Integration](../../sources/w-skills/ios-hig-design/references/system-integration.md)
- [iOS Typography Reference](../../sources/w-skills/ios-hig-design/references/typography.md)
- [iOS Widgets & App Extensions](../../sources/w-skills/ios-hig-design/references/widgets-extensions.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [تصميم الأشياء اليومية](design-everyday-things.md) (`design-everyday-things`)

## عن المؤلف

The **Apple Human Interface Guidelines** are written and maintained by Apple's Human Interface Design team, one of the most influential design organizations in technology. First published in 1984 alongside the original Macintosh, the HIG established principles---direct manipulation, consistency, user control---that defined graphical interface design and have evolved through iPhone, iPad, Apple Watch, and Vision Pro. It remains freely available at developer.apple.com as the essential reference for Apple platforms.

## المصدر

- الأصل: [wondelai/skills/ios-hig-design](https://github.com/wondelai/skills/tree/main/ios-hig-design) · الفورك: [yazeednasserw/w-skills/ios-hig-design](https://github.com/yazeednasserw/w-skills/tree/main/ios-hig-design)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
