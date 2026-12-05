# Release It! Framework (`release-it`)
الحزمة: معمارية الأنظمة · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Build production-ready systems with stability patterns: circuit breakers, bulkheads, timeouts, and retry logic. Use when the user mentions "production outage", "circuit breaker", "deployment pipeline", "chaos engineering", "retry storm", "health checks", "my service keeps crashing", "prevent cascading failures", or "make it resilient". Also trigger when designing resilient microservices, planning zero-downtime deployments, or capacity-planning for peak load. Covers stability patterns, capacity planning, deploy/release decoupling, and observability. For data systems, see ddia-systems. For system architecture, see system-design.

**المبدأ الأساسي:** **Every system will eventually be pushed beyond its design limits.** The question is not whether failures happen, but whether your system degrades gracefully or collapses catastrophically. Production-ready software is not just correct — it is resilient, observable, and operates through partial failures without human intervention.

## Scoring
**Goal: 8/8.** Score a production system by the Quick Diagnostic: **1 point per row answered "yes"** across the 8 checks (timeouts, circuit breakers, bulkheads, zero-downtime deploy, deep health checks, correlated telemetry, load-tested past peak, failure injection). Bands: **7-8** = every integration point is bounded, isolated, observable, and deploy/release are decoupled; **4-5** = some patterns present but ≥3 diagnostic rows fail (e.g. unbounded retries, shared pools, shallow health checks); **≤2** = relies on the happy path with no breakers, no capacity model, no failure testing. Always state the current score, the failing rows, and the specific fix for each.

## Quick Diagnostic (8 بنود)
Audit any production system:

| Question | If No | Action |
|----------|-------|--------|
| Does every outbound call have a timeout? | Calls hang, blocking threads | Add connect and read timeouts everywhere |
| Are circuit breakers on critical dependencies? | One failure takes down the system | Add breakers with tuned thresholds |
| Are pools isolated per dependency? | Failures cross-contaminate | Implement bulkheads with dedicated pools |
| Can you deploy without downtime? | Deployments cause outages | Rolling, blue-green, or canary deployment |
| Do health checks verify dependencies? | Dead instances receive traffic | Deep health checks testing DB, cache, queue |
| Are logs, metrics, and traces correlated? | Debugging means manual log searches | Distributed tracing with correlated IDs |
| Have you load-tested beyond expected peak? | Unknown failure mode under real load | Test to 2-3x peak; document the breaking point |
| Do you practice failure injection? | Resilience is theoretical | Start chaos engineering with low-risk experiments |
