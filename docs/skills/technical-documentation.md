# التوثيق التقني · Technical Documentation

`technical-documentation` · الحزمة: حرفية الكود · 10 بنود فحص · wondelai/skills v1.0.0 · MIT

> أنواع الوثائق الأربعة (Diátaxis: دروس، وأدلة، ومراجع، وشروحات)، وكتابتها وصيانتها. يحكم هل تخدم الوثائق قارئها فعلًا.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- وتُستدعى دائمًا بالاسم: «مرّره على `technical-documentation`».

**وصف المهارة كما في المصدر:**

> Audit, write, and improve developer documentation using Google's Developer Documentation Style Guide and Technical Writing courses. Use this skill for any documentation work, even when the user names no style guide: "audit our docs", "review this README", "write a README", "getting started guide", "how-to or tutorial", "API reference", "docstrings", "CLI help text", "changelog or release notes", "migration guide", or "our docs are confusing". Also use it when writing docs from code, rewriting a doc for clarity, fixing headings, procedures, or code samples, or enforcing consistent voice and terminology across a docs set — prefer it over editing documentation unaided. Covers reader and doc-type fit, second person and active voice, procedures, headings, lists and tables, code samples and placeholders, link text, notices, the word list, timeless docs, and accessibility. For code comments and naming, see clean-code. For marketing or landing-page copy, see storybrand-messaging.

## المبدأ الأساسي

**Write for the reader's task, not the product's feature list.** Google's guide asks for prose that is conversational but not frivolous, precise, and consistent, because a developer reading docs is trying to get something done, not to admire the product. Two framing rules from the guide shape everything below:

- **Guidelines, not rules.** Depart from the guide when doing so improves the content — established domain terminology wins — but stay consistent within the document.
- **Precedence.** A project's own style guide comes first, then Google's guide, then Merriam-Webster (spelling), the Chicago Manual of Style (general style), and the Microsoft Writing Style Guide (technical style).

Rules come in two layers. Structural and content rules (headings, procedures, code samples, second person, active voice, timeless docs, accessibility) apply to documentation in any language. Rules tagged `[EN]` (spelling, serial comma, contractions, the word list) apply only to English text — skip them for other languages, and never translate a document unless asked.

## كيف تحسب الدرجة

**Goal: 10/10.** Score = number of Quick Diagnostic rows passed (10 rows, 1 point each; the `[EN]` row auto-passes for non-English docs). Bands: **9-10** = ships as is; **7-8** = word- and voice-level edits only; **5-6** = restructure sections, then re-edit; **≤4** = rewrite from the doc-type skeleton. Blocking findings — wrong or unverifiable facts, a procedure that can't be completed, information that exists only in an image or in an image without alt text — are a separate gate: the doc is **not shippable** at any score until they're fixed. Report the score, the failed rows, and the exact edits that reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (10)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تقول الفقرة الأولى لمن الوثيقة وماذا سيستطيع القارئ أن يفعل؟ | Does the first paragraph say who the doc is for and what they'll be able to do? | Readers can't tell if they're on the right page | Add audience, outcome, and non-scope statements |
| 2 | هل نوع الوثيقة يناسب مهمة القارئ (درس، أو دليل، أو شرح، أو مرجع، أو README)؟ | Does the doc type match the reader's task (tutorial · how-to · concept · reference · README)? | Concept and steps interleave; nothing is findable | Split by type; link between pages |
| 3 | هل كل أمر وخيار ومعامل وسلوك مُتحقق منه مقابل الكود أو المستخدم؟ | Is every command, flag, parameter, and behavior verified against code or the user? | The doc teaches something false | Verify or mark `TODO(verify)`; not shippable until fixed |
| 4 | هل تُقرأ العناوين كفهرس (المهام بصيغة الأمر، والمفاهيم بأسماء)؟ | Do headings read as a sentence-case table of contents (tasks imperative, concepts noun phrases)? | Scanning fails; "-ing" headings hide the action | Rewrite headings; add one where each new task starts |
| 5 | هل كل التسلسلات خطوات مرقمة، بفعل واحد لكل خطوة، والشرط أولًا؟ | Are all sequences numbered steps, one imperative action each, condition first? | Readers miss steps or act before checking | Convert paragraphs to steps; move conditions forward |
| 6 | هل يسبق كل مثال كود جملة تنتهي بنقطتين، مع شرح المتغيرات المكتوبة بالأحرف الكبيرة؟ | Is every code sample introduced by a colon sentence, with `ALL_CAPS` placeholders explained? | Readers paste literals or don't know what the sample does | Add intro sentences; fix and explain placeholders |
| 7 | هل النص بالمخاطَب، والمبني للمعلوم، والزمن الحاضر، دون «من فضلك» أو «ببساطة» أو «فقط»، ودون أنسنة؟ | Is the text in second person, active voice, present tense, with no please/simply/just and no anthropomorphism? | Instructions read as narration | Rewrite sentence by sentence; cut filler |
| 8 | هل الروابط وصفية، والإحالات بصيغة «انظر»، وللصور نص بديل، وللجداول عناوين؟ | Are links descriptive, cross-refs "see"-based, images alt-texted, tables headed? | Screen readers and reflow break the page | Fix each; move image-only information into text |
| 9 | هل النص صالح دائمًا، بلا «حاليًا» أو «جديد» أو «قريبًا»، ولا إعلان مسبق عن ميزات؟ | Is it timeless — no "currently/new/soon", no pre-announced features? | The doc rots the day it ships | Remove time words; describe only shipped behavior |
| 10 | `[EN]` هل يتبع قائمة المصطلحات، والفاصلة التسلسلية، والاختصارات، والتهجئة الأمريكية، أو الدليل المحلي؟ | `[EN]` Does it follow the word list, serial comma, contractions, and American spelling — or the local guide? | Small inconsistencies erode trust | Apply the word list; run Vale if configured |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/technical-documentation/`](../../sources/w-skills/technical-documentation/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/technical-documentation.md`](../../product-agency-checker/references/skills/technical-documentation.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- About the Source
- Further Reading

المراجع التفصيلية المرفقة بالمهارة:

- [API Reference, Docstrings, and CLI Help](../../sources/w-skills/technical-documentation/references/api-reference.md)
- [Audit Checklist: Rule IDs, Severity, and Scoring](../../sources/w-skills/technical-documentation/references/audit-checklist.md)
- [Document Types](../../sources/w-skills/technical-documentation/references/document-types.md)
- [Procedures and Code](../../sources/w-skills/technical-documentation/references/procedures-and-code.md)
- [Release Notes, Changelogs, and Migration Guides](../../sources/w-skills/technical-documentation/references/release-notes.md)
- [Structure and Formatting](../../sources/w-skills/technical-documentation/references/structure-and-formatting.md)
- [Voice and Words](../../sources/w-skills/technical-documentation/references/voice-and-words.md)

## مهارات قريبة

- [الكود النظيف](clean-code.md) (`clean-code`)
- [رسالة StoryBrand](storybrand-messaging.md) (`storybrand-messaging`)

## المصدر

- الأصل: [wondelai/skills/technical-documentation](https://github.com/wondelai/skills/tree/main/technical-documentation) · الفورك: [yazeednasserw/w-skills/technical-documentation](https://github.com/yazeednasserw/w-skills/tree/main/technical-documentation)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
