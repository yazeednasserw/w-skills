# High Performance Browser Networking Framework (`high-perf-browser`)
الحزمة: معمارية الأنظمة · wondelai/skills v1.4.1 · MIT

**متى تُستخدم:** Optimize web performance through network protocols, resource loading, and browser rendering internals. Use when the user mentions "my site is slow", "Core Web Vitals", "HTTP/2 or HTTP/3", "resource hints", "network latency", "render blocking", "TCP/TLS optimization", "service worker", "Cache-Control or caching strategy", or "critical rendering path". Also trigger when diagnosing slow page loads, optimizing time to first byte, choosing between WebSocket and SSE, or reducing bundle sizes. For UI visual performance, see refactoring-ui. For font loading, see web-typography.

**المبدأ الأساسي:** **Latency, not bandwidth, is the bottleneck.** Most web performance problems stem from too many round trips, not too little throughput. A 5x bandwidth increase yields diminishing returns; a 5x latency reduction transforms the user experience.

## Scoring
**Goal: 10/10.** Score by how many of the eight Quick Diagnostic rows pass, weighted toward the field metrics: **9-10** = all eight pass (the four field-metric rows in the green plus content-hashing, HTTP/2+, minimized render-blocking, and compression); **5-6** = the four field-metric rows pass but one or more transport/caching/compression rows fail; **<=3** = any field-metric row is in the red. Always report the score, which diagnostic rows failed, and the specific fix for each.

## Quick Diagnostic (8 بنود)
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
