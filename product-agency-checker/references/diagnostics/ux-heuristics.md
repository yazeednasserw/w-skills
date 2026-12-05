# UX Heuristics Framework (`ux-heuristics`)
الحزمة: تصميم تجربة المستخدم · wondelai/skills v1.6.0 · MIT

**متى تُستخدم:** Evaluate and improve interface usability using heuristic analysis. Use when the user mentions "usability audit", "users are confused", "form usability", "navigation problems", "Nielsen heuristics", "cognitive walkthrough", or "is this easy to use". Also trigger when reviewing a design for usability issues, improving form-completion rates, or evaluating information architecture and navigation. Covers Krug's laws, Nielsen's 10 heuristics, severity ratings, dark-pattern recognition, and accessibility. For visual design fixes, see refactoring-ui. For conversion-focused audits, see cro-methodology.

**المبدأ الأساسي:** **"Don't Make Me Think"** — every page should be self-evident. If something requires thinking, it's a usability problem. Users have limited patience and cognitive bandwidth, so design for the scanning, satisficing, and muddling-through behavior described above.

## Scoring
**Goal: 10/10.** Audit the interface, rate every issue on the severity scale below, then score the interface from its Quick Diagnostic results: start at 10 and subtract per failed diagnostic row, weighted by the worst severity it triggers (catastrophic/major rows cost ~2, minor/cosmetic ~1). Bands: **9-10** = no severity-3+ issues and ≤1 failed diagnostic row; **6-8** = some major issues or several failed rows; **3-5** = a catastrophic issue or many failed rows; **≤2** = core tasks blocked. Always state the current score, the highest-severity issues, and the specific fixes needed to reach 10/10.

## Quick Diagnostic (10 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل أعرف فورًا أي موقع أو صفحة هذه؟ | Can I tell what site/page this is immediately? | Users are lost | Add clear logo, page title, breadcrumbs |
| 2 | هل الإجراء الرئيسي واضح؟ | Is the main action obvious? | Users don't know what to do | Visual hierarchy, single primary CTA |
| 3 | هل التنقل واضح؟ | Is the navigation clear? | Users can't find their way | Apply the Trunk Test, add "you are here" indicators |
| 4 | هل أجد البحث؟ | Can I find the search? | Goal-driven users are blocked | Visible search box in header |
| 5 | هل يُظهر النظام ما يحدث؟ | Does the system show what's happening? | Users lose trust and re-click | Loading states, confirmations, progress |
| 6 | هل رسائل الخطأ مفيدة؟ | Are error messages helpful? | Users get stuck | Plain language with a specific fix |
| 7 | هل يستطيع المستخدم التراجع أو العودة؟ | Can users undo or go back? | Users are afraid to act | Undo, cancel, and back options everywhere |
| 8 | هل يعمل دون تمرير المؤشر (hover)؟ | Does it work without hover? | Mobile/keyboard users excluded | Visible alternatives to hover interactions |
| 9 | هل كل العناصر التفاعلية مسماة؟ | Are all interactive elements labeled? | Users guess at icons | Text labels or descriptive tooltips |
| 10 | هل يوجد ما يجعلني أتوقف وأتساءل «ماذا؟» | Does anything make me stop and think "huh?" | Cognitive load too high | Simplify — if it needs explanation, redesign it |
