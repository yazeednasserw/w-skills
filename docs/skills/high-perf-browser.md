# أداء الشبكة في المتصفح · High Performance Browser Networking Framework

`high-perf-browser` · الحزمة: معمارية الأنظمة · 8 بنود فحص · wondelai/skills v1.4.1 · MIT

> منهج إيليا غريغوريك: زمن الاستجابة، وTCP وTLS وHTTP/2 و3، والتخزين المؤقت، ومسار العرض الحرج. يحكم على سرعة تحميل الصفحات.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** موقع أو صفحة هبوط، كود أو معمارية
- **في المسارات الموجهة:** [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 8)؛ [حسّن موقعًا](../journeys/improve-website.md) (المرحلة 6)
- وتُستدعى دائمًا بالاسم: «مرّره على `high-perf-browser`».

**وصف المهارة كما في المصدر:**

> Optimize web performance through network protocols, resource loading, and browser rendering internals. Use when the user mentions "my site is slow", "Core Web Vitals", "HTTP/2 or HTTP/3", "resource hints", "network latency", "render blocking", "TCP/TLS optimization", "service worker", "Cache-Control or caching strategy", or "critical rendering path". Also trigger when diagnosing slow page loads, optimizing time to first byte, choosing between WebSocket and SSE, or reducing bundle sizes. For UI visual performance, see refactoring-ui. For font loading, see web-typography.

## المبدأ الأساسي

**Latency, not bandwidth, is the bottleneck.** Most web performance problems stem from too many round trips, not too little throughput. A 5x bandwidth increase yields diminishing returns; a 5x latency reduction transforms the user experience.

**The foundation:** Every request passes through DNS resolution, TCP handshake, TLS negotiation, and HTTP exchange before a single byte of content arrives — each step adding round-trip latency. High-performance applications minimize round trips, parallelize requests, and eliminate unnecessary network hops. Understanding the protocol stack is the prerequisite for meaningful optimization.

## كيف تحسب الدرجة

**Goal: 10/10.** Score by how many of the eight Quick Diagnostic rows pass, weighted toward the field metrics: **9-10** = all eight pass (the four field-metric rows in the green plus content-hashing, HTTP/2+, minimized render-blocking, and compression); **5-6** = the four field-metric rows pass but one or more transport/caching/compression rows fail; **<=3** = any field-metric row is in the red. Always report the score, which diagnostic rows failed, and the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل زمن أول بايت (TTFB) أقل من 800 مللي ثانية؟ | Is TTFB under 800ms? | Server or network too slow | CDN, server caching, check backend |
| 2 | هل عرض أكبر عنصر (LCP) أقل من 2.5 ثانية؟ | Is LCP under 2.5s? | Largest element loads too late | Preload LCP resource; `fetchpriority="high"` |
| 3 | هل الاستجابة للتفاعل (INP) أقل من 200 مللي ثانية؟ | Is INP under 200ms? | Main thread blocked | Break long tasks; defer non-critical JS |
| 4 | هل إزاحة التخطيط التراكمية (CLS) أقل من 0.1؟ | Is CLS under 0.1? | Elements shift after render | Explicit dimensions; reserve space |
| 5 | هل الأصول الثابتة مسماة ببصمة محتواها ومخزنة مؤقتًا؟ | Are static assets content-hashed and cached? | Repeat visitors re-download | Hashed filenames + `Cache-Control: immutable` |
| 6 | هل HTTP/2 أو HTTP/3 مفعّل؟ | Is HTTP/2 or HTTP/3 enabled? | No multiplexing or header compression | Enable HTTP/2 on server; HTTP/3 via CDN |
| 7 | هل الموارد التي تحجب العرض في حدها الأدنى؟ | Are render-blocking resources minimized? | CSS and sync JS delay first paint | Inline critical CSS; `defer` scripts; prune unused CSS |
| 8 | هل الضغط مفعّل (Brotli أو Gzip)؟ | Is compression enabled (Brotli/Gzip)? | Uncompressed text transfers | Enable Brotli on server/CDN; Gzip fallback |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/high-perf-browser/`](../../sources/w-skills/high-perf-browser/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/high-perf-browser.md`](../../product-agency-checker/references/skills/high-perf-browser.md). أقسامه:

- Core Principle
- Scoring
- The High Performance Browser Networking Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Caching Strategies](../../sources/w-skills/high-perf-browser/references/caching-strategies.md)
- [Core Web Vitals Optimization](../../sources/w-skills/high-perf-browser/references/core-web-vitals.md)
- [HTTP Protocol Evolution](../../sources/w-skills/high-perf-browser/references/http-protocols.md)
- [Network Fundamentals](../../sources/w-skills/high-perf-browser/references/network-fundamentals.md)
- [Real-Time Communication](../../sources/w-skills/high-perf-browser/references/real-time-communication.md)
- [Resource Loading and Critical Rendering Path](../../sources/w-skills/high-perf-browser/references/resource-loading.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [الطباعة على الويب](web-typography.md) (`web-typography`)

## عن المؤلف

**Ilya Grigorik** is a web performance engineer who spent over a decade at Google working on Chrome, web platform performance, and HTTP standards, and co-chaired the W3C Web Performance Working Group. His book *High Performance Browser Networking* (O'Reilly, 2013) is widely regarded as the definitive reference on how browsers interact with the network.

## المصدر

- الأصل: [wondelai/skills/high-perf-browser](https://github.com/wondelai/skills/tree/main/high-perf-browser) · الفورك: [yazeednasserw/w-skills/high-perf-browser](https://github.com/yazeednasserw/w-skills/tree/main/high-perf-browser)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
