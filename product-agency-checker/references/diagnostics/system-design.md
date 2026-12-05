# System Design Framework (`system-design`)
الحزمة: معمارية الأنظمة · wondelai/skills v1.4.1 · MIT

**متى تُستخدم:** Design scalable distributed systems using structured approaches for load balancing, caching, database scaling, and message queues. Use when the user mentions "system design", "scale this", "high availability", "rate limiter", "design a URL shortener", "design Twitter", "design Uber", "design a news feed", "system design interview", "capacity planning", or "distributed architecture". Also trigger when estimating infrastructure requirements, choosing between microservices and monoliths, or designing for millions of concurrent users. Covers common system designs (TinyURL, feeds, chat) and back-of-the-envelope estimation. For data fundamentals, see ddia-systems. For resilience, see release-it.

**المبدأ الأساسي:** **Start with requirements, not solutions.** Jumping to architecture before understanding constraints produces over- or under-engineered systems. Scalable systems are assembled from well-understood building blocks (load balancers, caches, queues, databases, CDNs) — the skill lies in choosing the right blocks, sizing them with estimates, and owning the tradeoffs each choice introduces.

## Scoring
**Goal: 10/10.** Score a design by how many of the eight Quick Diagnostic rows it satisfies — `score = round(passed / 8 × 10)`: 9-10 = all/nearly all rows pass — explicit requirements, real estimates, redundancy, a stated DB-scaling and caching strategy, async via queues, monitoring, and a deployment plan, with tradeoffs named; 5-6 = the design works but skips estimation, redundancy, or operations; <=3 = architecture proposed before requirements or estimates exist. Always state the current score, name the failing diagnostic rows, and give the specific fix for each.

## Quick Diagnostic (8 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل المتطلبات الوظيفية وغير الوظيفية مسرودة؟ | Are functional and non-functional requirements listed? | Design rests on assumptions | Write down features, DAU, QPS, storage, latency and availability SLAs |
| 2 | هل يوجد تقدير للطلبات في الثانية وللتخزين؟ | Is there a QPS and storage estimate? | Capacity is a guess | DAU x actions / 86400 for QPS; records x size x retention for storage |
| 3 | هل لكل مكوّن بديل احتياطي؟ | Is every component redundant? | Single points of failure | Add replicas, failover, or multi-AZ per component |
| 4 | هل استراتيجية توسيع قاعدة البيانات محددة؟ | Is the database scaling strategy defined? | You hit a wall under growth | Vertical first, then read replicas, then sharding with a clear shard key |
| 5 | هل يوجد تخزين مؤقت للمسارات كثيفة القراءة؟ | Is there a cache for read-heavy paths? | Database takes unnecessary load | Redis/Memcached cache-aside with defined TTL |
| 6 | هل تستخدم المسارات غير المتزامنة طوابير؟ | Are async paths using queues? | Tight coupling, cascading failures | Decouple with Kafka/SQS for jobs, notifications, analytics |
| 7 | هل توجد خطة مراقبة وتنبيه؟ | Is there a monitoring and alerting plan? | Blind to production failures | Define metrics, log aggregation, tracing, alert thresholds |
| 8 | هل استراتيجية النشر محددة؟ | Is the deployment strategy defined? | Risky all-at-once releases | Rolling, blue-green, or canary with automated rollback |
