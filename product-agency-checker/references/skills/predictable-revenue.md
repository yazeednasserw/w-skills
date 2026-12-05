<!-- النص الكامل لمهارة predictable-revenue من wondelai/skills عبر w-skills (436074a)، دون تعديل: SKILL.md أولًا، ثم ملفات references/ بترتيبها (8). الروابط النسبية مثل references/x.md تعني القسم «FILE: references/x.md» في هذا الملف. -->

---
name: predictable-revenue
description: 'Build a scalable outbound B2B sales machine with specialized roles (SDR, AE, CSM). Use when the user mentions "outbound sales", "Cold Calling 2.0", "cold email sequences", "sales pipeline", "SDR process", "sales development", "build an outbound sales team", or "fill my pipeline". Also trigger when setting up a B2B SaaS sales team from scratch or building a lead-qualification framework to improve close rates. Covers the three lead types (seeds/nets/spears), role specialization, the referral-email method, ANUM qualification, and pipeline math. For offer design, see hundred-million-offers. For persuasion science, see influence-psychology.'
license: MIT
metadata:
  author: wondelai
  version: "1.4.0"
---

# Predictable Revenue Framework

A systematic approach to building a scalable, predictable B2B sales machine — the outbound prospecting system that helped Salesforce add $100M in recurring revenue.

## Core Principle

**Predictable lead generation drives predictable revenue.** The biggest mistake in sales is having the same people prospect AND close — specialization creates a repeatable, scalable machine. Traditional cold calling is dead; Cold Calling 2.0 (mass, personalized cold emails that generate referrals to the right person) is the new outbound.

## Scoring

**Goal: 10/10.** Score a sales process 0-10 by awarding 2 points for each of the five [Quick Diagnostic](#quick-diagnostic) rows it satisfies (prospecting/closing separated, defined outbound process, 3-month pipeline predictability, known lead-type mix, standardized SDR→AE handoff). Bands: **9-10** = role separation plus a repeatable process that predicts pipeline; **5-6** = some specialization but ad-hoc prospecting or unpredictable pipeline; **≤3** = one person prospects and closes, revenue depends on heroics. Always give the current score and the specific diagnostic rows blocking 10/10.

## The Three Types of Leads

**Not all leads are equal — treat them differently.**

| Type | Source | Conversion | Cost | Example |
|------|--------|------------|------|---------|
| **Seeds** | Word of mouth, referrals, organic | Highest | Lowest (takes time) | Customer referral, NPS-driven |
| **Nets** | Marketing campaigns, inbound | Medium | Medium | Content, SEO, webinars |
| **Spears** | Outbound prospecting | Lower but predictable | Higher (people-intensive) | Cold Calling 2.0 |

**Key insight:** Most companies over-invest in nets and under-invest in spears; seeds are the best but can't be manufactured quickly. Invest accordingly — customer success and referral programs (seeds), content and paid acquisition (nets), SDR team (spears).

See [references/lead-types.md](references/lead-types.md) when deciding where to invest — it sizes the seeds/nets/spears budget split by company stage.

## Sales Role Specialization

**The #1 principle: separate prospecting from closing.** When AEs prospect and close, they hate prospecting and pipeline becomes feast-or-famine.

| Role | Focus | Metrics |
|------|-------|---------|
| **SDR (Sales Development Rep)** | Outbound prospecting → qualified opportunities | Qualified meetings/month |
| **MDR (Market Development Rep)** | Inbound lead qualification | Qualified leads/month |
| **AE (Account Executive)** | Close deals | Revenue closed, win rate |
| **CSM (Customer Success Manager)** | Retain and grow accounts | Retention, expansion revenue |

### SDR (Sales Development Rep)

Generate qualified pipeline: research target accounts, send Cold Calling 2.0 emails, get referred to the right person, qualify with ANUM, pass to AEs. Not their job: closing, inbound leads, or existing customers. One SDR typically generates 10-20 qualified opportunities per month — measure opportunities, response rate, meetings booked, and pipeline value.

### AE (Account Executive)

Close deals from qualified pipeline: run discovery, demo, negotiate, close, hand off to CSM. Not their job: prospecting (SDR), inbound qualification (MDR), or post-sale management (CSM). Measure revenue closed, win rate, average deal size, and sales cycle length.

### CSM (Customer Success Manager)

Retain and grow accounts: onboard, drive adoption, surface expansion opportunities, prevent churn. Measure net revenue retention, churn rate, expansion revenue, and NPS/CSAT.

**The virtuous cycle:** SDR generates pipeline → AE closes → CSM retains/grows → happy customer refers (Seeds).

See [references/roles.md](references/roles.md) when defining a new role or org chart — it has full charters, career paths, and hiring profiles for each role.

## Cold Calling 2.0

**Outbound prospecting that replaces traditional cold calling**, which fails on every front: 1-3% connection rate, gatekeepers, brand damage, no scalability.

```
1. Build list → 2. Send mass email → 3. Get referral → 4. Call the referral → 5. Qualify
```

### Step 1: Build Target Account List

Define your Ideal Customer Profile (company size, industry, tech stack, geography, pain points), then build the list via LinkedIn Sales Navigator, ZoomInfo/Apollo/Clearbit, or industry directories. Target 200-500 accounts per SDR per quarter.

### Step 2: The Referral Email

**The core innovation: don't email the decision maker — email above them and ask for a referral down.** Senior people forward emails, and referrals get 3-5x higher response because the introduction comes from inside the company. The email asks one thing — "who is the right person?" — under 100 words, no pitch, no attachments, no links, easy to forward. Response rate: 9-15% vs. 1-3% for traditional cold emails. For the verbatim template, subject-line open-rate table, and the full Day 1/3/7/14/30 sequence bodies, open [references/cold-calling-2.md](references/cold-calling-2.md).

### Step 3: Follow Up

| Day | Action |
|-----|--------|
| 1 | Send referral email |
| 3 | Follow up if no response |
| 7 | Second follow-up (different angle) |
| 14 | Break-up email ("Should I close your file?") |
| 30 | Re-engage (new trigger event or content) |

The **break-up email** on Day 14 often draws the highest response in the sequence — people respond to losing the opportunity (scarcity).

### Step 4: Qualify with ANUM

| Criteria | Question | Strong Signal | Weak Signal |
|----------|----------|---------------|-------------|
| **A**uthority | Can this person decide? | Decision maker or strong influencer | No buying power |
| **N**eed | Do they have the problem you solve? | Active pain, seeking solutions | "Nice to have" |
| **U**rgency | When must they solve it? | This quarter, budget allocated | "Someday" |
| **M**oney | Can they afford it? | Budget exists, within range | No budget, too expensive |

Call structure: rapport (2 min) → set agenda ("understand your situation, see if there's a fit") → discovery questions with ANUM built in (10-15 min) → next steps (if qualified, schedule AE demo).

### Step 5: Hand Off to AE

Include account background and ICP match, contact details and role, pain points, ANUM notes, agreed next steps, and competitive intel. SDR introduces AE on a brief 3-way call or email, then drops off.

**Ethical boundary:** Comply with spam laws (CAN-SPAM, GDPR) and honor opt-outs immediately — including removing a hostile "stop emailing me" from the sequence on the spot, not at the next scheduled touch.

See [references/qualification.md](references/qualification.md) when running the ANUM discovery call — it has the full discovery question bank per criterion.

## Pipeline Math

Work backward from the revenue goal:

```
Revenue Goal ÷ Average Deal Size = Deals Needed
Deals Needed ÷ Win Rate = Opportunities Needed
Opportunities Needed ÷ SDR Conversion = Prospects Needed
Prospects Needed ÷ Response Rate = Emails Needed
```

**Example:** $1M ARR ÷ $20K deals = 50 deals; ÷ 25% win rate = 200 opportunities; at 10% response rate and 10% response-to-qualified conversion = 20,000 emails ≈ 2-3 SDRs (each sends 300-500/month).

| Metric | Benchmark |
|--------|-----------|
| Emails per SDR per day | 50-100 |
| Response rate | 9-15% |
| Qualified opportunities per SDR per month | 10-20 |
| AE demo-to-close rate | 20-30% |
| Average sales cycle | 30-90 days |

See [references/pipeline-math.md](references/pipeline-math.md) when sizing the SDR team to a revenue target — it has the full capacity-planning and revenue-modeling templates.

## Building the Sales Development Team

See [references/case-studies.md](references/case-studies.md) when you want a worked precedent for standing up or scaling the machine — it walks through Salesforce, HubSpot, and other implementations with starting state, results, and failure modes.

### Hiring SDRs

Hire for coachability (the most important trait), curiosity, strong writing, resilience, and organization — experience is optional. Source recent graduates, career changers, and internal transfers. Career path: SDR (6-18 months) → Senior SDR → AE or SDR Manager.

### SDR Ramp Time

| Phase | Timeline | Expectations |
|-------|----------|-------------|
| Training | Weeks 1-2 | Product knowledge, tools, process |
| Shadowing | Weeks 3-4 | Observe experienced SDRs, practice |
| Ramping | Months 2-3 | 50% of quota |
| Full quota | Month 4+ | 100% of quota |

Expect 3-4 months to full productivity.

### SDR Compensation

Base + variable, typically 60/40 or 70/30. Pay variable per qualified opportunity generated, with bonuses for opportunities that close and for exceeding quota.

See [references/team-building.md](references/team-building.md) when hiring or building the comp plan — it has interview scorecards, the onboarding curriculum, and detailed compensation structures.

## Metrics and Dashboards

### Leading Indicators (Predictive)

Emails sent per SDR per day, response rate, meetings booked per week, qualified opportunities per month, pipeline value generated.

### Lagging Indicators (Results)

Revenue closed, win rate, average deal size, sales cycle length, customer acquisition cost (CAC).

### Efficiency Metrics

Cost per qualified opportunity, SDR:AE ratio (typically 2-3 SDRs per AE), LTV:CAC (target >3:1), payback period.

**Cadence:** daily activity metrics → weekly pipeline → monthly revenue → quarterly efficiency.

See [references/metrics.md](references/metrics.md) when building the sales dashboard — it has KPI definitions, formulas, and dashboard layouts by cadence.

## Common Mistakes

| Mistake | Why It Fails | Fix |
|---------|-------------|------|
| **AEs prospecting** | Feast-or-famine pipeline | Hire dedicated SDRs |
| **Long, pitchy emails** | Low response rate | Short, referral-focused emails |
| **No ICP definition** | Effort wasted on wrong accounts | Define ICP before hiring SDRs |
| **Too few SDRs** | Not enough pipeline | Work backward from revenue goal |
| **No hand-off process** | Leads fall through cracks | Standardize SDR→AE handoff |
| **Measuring activity, not results** | Busy but not productive | Track qualified opportunities, not emails |

## Quick Diagnostic

Audit any B2B sales process:

| Question | If No | Action |
|----------|-------|--------|
| Are prospecting and closing separated? | SDRs doing both = bottleneck | Create dedicated SDR role |
| Is there a defined outbound process? | Ad-hoc prospecting | Implement Cold Calling 2.0 |
| Can you predict pipeline 3 months out? | Revenue is unpredictable | Build pipeline math model |
| Do you know your lead type mix? | Over-reliance on one source | Balance seeds, nets, spears |
| Is SDR→AE handoff standardized? | Leads lost in transition | Create handoff checklist |

## Further Reading

For the complete system:

- [*"Predictable Revenue"*](https://www.amazon.com/Predictable-Revenue-Business-Practices-Salesforce-com/dp/0984380213?tag=wondelai00-20) by Aaron Ross & Marylou Tyler
- [*"From Impossible to Inevitable"*](https://www.amazon.com/Impossible-Inevitable-Hyper-Growth-Companies-Predictable/dp/1119166713?tag=wondelai00-20) by Aaron Ross & Jason Lemkin (scaling to $100M+ ARR)

## About the Author

**Aaron Ross** built the outbound sales process at Salesforce.com that added $100M+ in recurring revenue, and co-founded Predictable Revenue Inc. His book *Predictable Revenue* — known as "The Bible of Outbound Sales" — made Cold Calling 2.0 the standard for B2B outbound prospecting.


<!-- ============================================================ -->
<!-- FILE: references/case-studies.md -->

# Predictable Revenue Case Studies

These case studies illustrate how companies at different stages and in different industries have implemented the Predictable Revenue methodology. Each follows the same structure: starting state, system implemented, results, timeline, and key lessons. The final sections cover common patterns in successful implementations and failure modes.

## Case Study 1: Salesforce — The Original Playbook

### Company Profile

- **Company:** Salesforce.com
- **Stage at implementation:** Post-IPO, ~$30M ARR
- **Deal size:** $20K-$100K+ ACV
- **Industry:** Enterprise SaaS (CRM)

### Starting State

Salesforce had a large sales force, but AEs were responsible for both prospecting and closing. Pipeline was inconsistent. Some AEs thrived on relationships and referrals; others struggled to fill their pipeline. There was no systematic outbound engine, and growth was becoming harder to predict.

### System Implemented

Aaron Ross was hired to build an outbound prospecting team from scratch. He implemented:

| Component | Details |
|-----------|---------|
| **Role specialization** | Created dedicated SDR team (initially called "Market Response Reps") separate from AEs |
| **Cold Calling 2.0** | Replaced phone-based cold calling with mass personalized referral emails |
| **ICP targeting** | Focused on specific company sizes and industries where Salesforce had proven product-market fit |
| **Pipeline math** | Built a model connecting email volume to pipeline to revenue |
| **Metrics and process** | Standardized sequences, qualification criteria, and handoff process |

### Results

| Metric | Before | After |
|--------|--------|-------|
| Pipeline generation | Inconsistent, AE-dependent | Predictable, SDR-driven |
| New ARR attributed to outbound | Minimal, unmeasured | $100M+ in incremental recurring revenue |
| SDR team size | 0 | 12+ SDRs |
| Response rate | N/A (phone-based) | 9-15% on referral emails |
| Pipeline predictability | Low | High (could forecast 3-6 months out) |

### Timeline

| Phase | Duration |
|-------|----------|
| Initial concept and first SDR | Month 1-2 |
| First results and proof of concept | Month 3-4 |
| Expanded team to 5 SDRs | Month 5-8 |
| Full-scale SDR organization | Month 9-18 |
| $100M in attributable revenue | Over 3-4 years |

### Key Lessons

1. Separating prospecting from closing unlocked massive, repeatable growth.
2. The referral email outperformed traditional cold calls by 5-10x.
3. Pipeline math made revenue predictable for the first time.
4. SDRs did not need sales experience; coachability and writing skills mattered more.
5. The system scaled linearly: more SDRs meant proportionally more pipeline.

## Case Study 2: HubSpot — Inbound Meets Outbound

### Company Profile

- **Company:** HubSpot
- **Stage at implementation:** Growth stage, ~$50M-$100M ARR
- **Deal size:** $5K-$30K ACV
- **Industry:** Marketing and sales SaaS

### Starting State

HubSpot built its brand on inbound marketing and had a powerful inbound lead generation engine. However, inbound alone could not sustain their growth targets. They needed to add outbound without cannibalizing or conflicting with their inbound philosophy.

### System Implemented

| Component | Details |
|-----------|---------|
| **Dual-track model** | Separate SDR team (outbound) alongside MDR team (inbound qualification) |
| **ICP-driven outbound** | Targeted companies that fit their ideal profile but had not discovered HubSpot organically |
| **Content-led outreach** | SDR emails referenced HubSpot content (reports, tools, blog posts) as value-add |
| **Tight marketing-sales alignment** | Marketing provided ICP data, content assets, and trigger event intelligence to SDRs |
| **Career path** | Clear SDR-to-AE pipeline; SDR role positioned as a launching pad |

### Results

| Metric | Before (Inbound Only) | After (Inbound + Outbound) |
|--------|----------------------|---------------------------|
| Pipeline coverage | 2-2.5x | 3.5-4x |
| Revenue growth rate | Strong but decelerating | Reaccelerated to 30%+ YoY |
| New customer segments | Limited to inbound-aware companies | Expanded to companies not yet aware of HubSpot |
| SDR headcount | 0 outbound SDRs | 40+ SDRs at scale |
| Predictability | Good (inbound is somewhat seasonal) | Excellent (outbound smoothed seasonality) |

### Timeline

| Phase | Duration |
|-------|----------|
| Pilot: 3-5 outbound SDRs | Month 1-3 |
| Validated outbound model | Month 4-6 |
| Scaled to 15+ SDRs | Month 7-12 |
| Full outbound organization (40+) | Year 2-3 |

### Key Lessons

1. Inbound and outbound are complementary, not competing.
2. Using content in outbound emails bridges the gap between the two approaches.
3. Having separate MDR (inbound) and SDR (outbound) teams prevented role confusion.
4. Outbound was essential to reaching companies that would never discover HubSpot through content alone.

## Case Study 3: DataFlow (Mid-Market SaaS)

### Company Profile

- **Company:** DataFlow (anonymized mid-market SaaS)
- **Stage at implementation:** Growth stage, ~$8M ARR
- **Deal size:** $15K-$40K ACV
- **Industry:** Data analytics / business intelligence

### Starting State

DataFlow had 8 AEs doing their own prospecting. Pipeline was boom-and-bust: AEs would prospect hard when pipeline was thin, then abandon prospecting to close deals when pipeline filled up. Revenue was growing but unpredictably. The CEO could not forecast next quarter reliably.

### System Implemented

| Component | Details |
|-----------|---------|
| **Hired 3 SDRs** | Dedicated outbound role, removed prospecting from AEs |
| **Defined ICP** | Focused on companies with 200-2,000 employees using legacy BI tools |
| **Cold Calling 2.0** | Referral email sequences targeting VP of Analytics / CDO |
| **ANUM qualification** | Standardized what "qualified" means before handoff to AE |
| **Pipeline math model** | Built revenue model from email volume through to closed revenue |
| **Weekly metrics review** | SDR manager tracked activity and conversion weekly |

### Results

| Metric | Before | After (12 Months) |
|--------|--------|-------------------|
| Pipeline coverage | 1.5-2x (inconsistent) | 3.5x (consistent) |
| AE quota attainment (team avg) | 62% | 84% |
| Sales cycle length | 75 days | 58 days |
| Revenue growth | 22% YoY | 41% YoY |
| Forecast accuracy | +/- 40% | +/- 12% |

### Timeline

| Phase | Duration |
|-------|----------|
| Hired SDR Manager and first 2 SDRs | Month 1-2 |
| Onboarding and training | Month 2-3 |
| First qualified opportunities generated | Month 3-4 |
| SDRs at full productivity | Month 5-6 |
| Hired 3rd SDR, system fully running | Month 7-8 |
| Revenue impact visible | Month 9-12 |

### Key Lessons

1. AEs became dramatically more effective when freed from prospecting.
2. Pipeline predictability improved the CEO's ability to plan hiring, spend, and fundraising.
3. The SDR role attracted hungry early-career talent who brought energy and volume.
4. The 3-4 month ramp was accurate; patience during ramp was essential.

## Case Study 4: LaunchPad (Startup Scaling from Founder-Led Sales)

### Company Profile

- **Company:** LaunchPad (anonymized early-stage startup)
- **Stage at implementation:** Early growth, ~$1.5M ARR
- **Deal size:** $8K-$15K ACV
- **Industry:** HR tech SaaS

### Starting State

The two co-founders had sold the first $1.5M through personal networks, conference talks, and warm introductions. They were running out of personal connections and needed a repeatable, scalable way to generate pipeline. Neither founder wanted to keep selling full-time.

### System Implemented

| Component | Details |
|-----------|---------|
| **First SDR hire** | One SDR, reporting directly to co-founder (CEO) |
| **ICP definition** | Companies with 100-500 employees, VP of HR as buyer |
| **Simple tech stack** | Apollo for contact data, Outreach for sequences, HubSpot CRM |
| **Referral email approach** | CEO's personal brand in email signature boosted response rate |
| **Founder closes** | SDR generated meetings, CEO ran demos and closed deals |
| **Week-by-week onboarding** | CEO trained SDR on product, ICP, and messaging |

### Results

| Metric | Before (Founder-Led) | After (SDR + Founder) |
|--------|---------------------|----------------------|
| Pipeline source | 90% personal network | 40% personal, 60% outbound |
| Qualified meetings per month | 4-6 (founder's time limited) | 12-18 (SDR generating, founder closing) |
| Revenue growth | Stalling (founder bandwidth maxed) | 70% increase in first year |
| Founder time on selling | 60% of time | 25% of time (demos and closes only) |

### Timeline

| Phase | Duration |
|-------|----------|
| SDR job posting and hiring | Month 1 |
| Onboarding (founder-led) | Month 2 |
| Ramp and first meetings | Month 3-4 |
| Full productivity | Month 5 |
| Hired second SDR and first AE | Month 9 |

### Key Lessons

1. A single SDR hire can transform founder-led sales by freeing founder time.
2. The founder's personal brand (title, company) in emails boosts response rates.
3. Keep the tech stack simple at this stage; do not over-engineer.
4. The transition from founder-closes-everything to SDR-AE split is the critical scaling moment.
5. Hire the SDR before the AE; the founder can close while you validate outbound.

## Case Study 5: Meridian Systems (Enterprise Company)

- **Company:** Meridian Systems (anonymized), ~$80M ARR, $100K-$500K ACV, enterprise ERP
- **Starting state:** Large AE team selling into Fortune 500 via relationships and inbound RFPs. No proactive outbound. Growth slowing.
- **System:** 8 account-based SDRs in pods with AEs, multi-channel sequences (email + LinkedIn + phone), executive-level Cold Calling 2.0 referencing board concerns, ANUM for initial qualification with handoff to MEDDIC

| Metric | Before | After (18 Months) |
|--------|--------|-------------------|
| New logo acquisition | 8-10/year | 18-22/year |
| Pipeline from outbound | ~5% | ~35% |
| Average outbound deal size | N/A | $180K ACV |
| Sales cycle (outbound vs. inbound RFP) | N/A | 120 days vs. 180 days |

**Timeline:** SDR team design and hiring (Month 1-3), training (Month 3-5), first enterprise opps (Month 5-7), full productivity (Month 10-12), revenue impact (Month 12-18).

**Key Lessons:** Enterprise outbound requires longer ramp and deeper personalization. SDR-AE pods beat centralized SDR pools for large deals. Multi-channel is necessary at the enterprise level. SDR-sourced deals had shorter cycles than RFP deals because the SDR shaped the conversation from the start.

## Case Study 6: BrightPath Consulting (Services Company)

- **Company:** BrightPath Consulting (anonymized), ~$12M revenue, $50K-$200K per engagement, management consulting
- **Starting state:** Relied on partner referrals and repeat business (Seeds). When a major partner changed strategy, revenue dropped 25% in two quarters. No outbound capability.
- **System:** Adapted Cold Calling 2.0 as "executive briefing requests," hired 2 BDAs (Business Development Associates), thought leadership sequences offering whitepapers and roundtable invitations, rebuilt referral program in parallel

| Metric | Before | After (12 Months) |
|--------|--------|-------------------|
| Revenue from new logos | 15% | 40% |
| New client meetings/month | 2-3 | 10-14 |
| Revenue growth | -25% (declining) | +18% (growing) |
| Dependency on single referral source | 60% | 20% |

**Timeline:** Adapted methodology (Month 1-2), hired and onboarded BDAs (Month 2-4), first outbound meetings (Month 4-5), outbound exceeds referrals (Month 8-10).

**Key Lessons:** The model works for services when messaging feels consultative. Offering insights and benchmarks generates higher response rates. Outbound reduces dangerous referral dependency. SDR titles and language should match professional culture.

## Common Patterns in Successful Implementations

Across all case studies, several patterns appear consistently.

| Pattern | Description |
|---------|-------------|
| **Start small, prove first** | Begin with 1-3 SDRs. Do not hire 10 until you know it works. |
| **Define ICP before hiring** | Know who you are targeting before asking SDRs to target them. |
| **Expect 3-6 months to first results** | Hiring, onboarding, ramp, and pipeline creation take time. |
| **Separate the roles** | SDRs prospect, AEs close. No exceptions. |
| **Track everything** | Pipeline math does not work without data. Instrument from day one. |
| **Iterate messaging constantly** | The first email templates are never the best. Test and improve. |
| **Invest in the manager** | SDR teams without a good manager stall. |

## Typical Timeline: Implementation to Predictable Revenue

| Phase | Duration | Milestone |
|-------|----------|-----------|
| Planning and ICP definition | Month 1 | ICP documented, target accounts identified |
| First SDR hire(s) | Month 1-2 | SDRs onboarded and in training |
| Training and ramp | Month 2-4 | SDRs sending emails, handling responses |
| First qualified opportunities | Month 3-5 | Proof that outbound generates real pipeline |
| Pipeline math calibration | Month 4-7 | Conversion rates based on real data |
| Consistent pipeline generation | Month 6-9 | SDRs at quota, pipeline is steady |
| Revenue impact | Month 9-15 | Closed deals from SDR-sourced pipeline |
| Predictable revenue | Month 12-18 | Can forecast next quarter's outbound revenue within 15% |

## What Goes Wrong: Failure Patterns

| Failure Pattern | What Happens | How to Avoid |
|-----------------|-------------|-------------|
| **Hire before process** | SDRs are hired with no ICP, no sequences, no tools | Define ICP and build first sequences before the first SDR starts |
| **No SDR manager** | SDRs get no coaching, inconsistent performance | Hire or designate a manager when you have 3+ SDRs |
| **Wrong ICP** | SDRs email the wrong companies, no responses | Validate ICP with existing customer data before scaling outbound |
| **Impatient leadership** | Expect revenue in month 2, pull the plug in month 4 | Set expectations: 9-15 months to meaningful revenue impact |
| **AEs reject SDR leads** | "These leads are not qualified" | Align on qualification criteria (ANUM scoring) before launching |
| **No feedback loop** | SDRs never learn what happened to their leads | Weekly SDR-AE sync on lead quality and outcomes |
| **Copy-paste without adaptation** | Implement the Salesforce playbook without adjusting for stage, deal size, or industry | Adapt ICP, messaging, and sequence cadence to your context |
| **Underfunding tools** | SDRs manually research and send emails | Invest in sequencing, data, and CRM tools from day one |


<!-- ============================================================ -->
<!-- FILE: references/cold-calling-2.md -->

# Cold Calling 2.0: The Complete Methodology

Cold Calling 2.0 replaces traditional cold calling with a systematic, email-first outbound prospecting method. Instead of dialing strangers and getting blocked by gatekeepers, you send short, personalized emails that ask for a referral to the right person inside the target company. This guide covers every aspect of the methodology: templates, sequences, personalization, testing, response handling, and metrics.

## Why Traditional Cold Calling Fails

| Traditional Cold Calling | Cold Calling 2.0 |
|--------------------------|-------------------|
| Call the decision maker directly | Email above the decision maker, ask for referral |
| 1-3% connection rate | 9-15% response rate |
| Gatekeepers block you | Email bypasses gatekeepers |
| Interruptive and annoying | Short, helpful, easy to forward |
| Damages brand reputation | Builds professional reputation |
| Hard to scale | Scales with SDR headcount |
| No data trail | Every touchpoint is tracked |

## The Referral Email

The referral email is the core innovation. You email someone senior at the target company and ask them to point you to the right person. You do not pitch. You do not ask for a meeting. You ask for a referral.

### Why the Referral Email Works

1. **Senior people are helpful.** Executives receive requests and delegate constantly. Forwarding an email to the right person is a 10-second task.
2. **The forward creates a warm introduction.** When a VP forwards your email to a director with "Can you handle this?", you now have an internal referral.
3. **It is respectful.** You acknowledge you might have the wrong person and ask for help, not a meeting.
4. **It is short.** Easy to read on mobile, easy to forward, easy to respond to.

### The Referral Email Template

**Subject:** Quick question

**Body:**

> Hi [First Name],
>
> I'm not sure if you're the right person to speak with about [specific topic] at [Company], but I was hoping you could point me to the right person.
>
> We help [companies like theirs / specific peer companies] with [one-sentence value prop].
>
> Would you mind pointing me to the right person to talk to?
>
> Thanks,
> [Your name]
> [Title, Company]

### Template Rules

| Rule | Why |
|------|-----|
| Under 100 words | Longer emails get skipped |
| No attachments | Triggers spam filters, adds friction |
| No links | Looks like marketing, triggers spam |
| No pitch | You are asking for help, not selling |
| One clear ask | "Point me to the right person" — nothing else |
| Specific value prop | Generic emails feel like spam |
| No HTML formatting | Plain text feels personal |

## Email Subject Line Best Practices

The subject line determines whether your email gets opened. Keep it simple and curiosity-driven.

### Subject Lines That Work

| Subject Line | Open Rate Range | Why It Works |
|--------------|----------------|-------------|
| Quick question | 55-65% | Short, triggers curiosity |
| [Company] + [Your Company] | 45-55% | Specific, implies relevance |
| Question about [department] | 45-55% | Targeted, not salesy |
| Trying to connect | 40-50% | Honest, low pressure |
| [Mutual connection] suggested I reach out | 55-65% | Social proof, warm feel |

### Subject Lines to Avoid

| Subject Line | Why It Fails |
|--------------|-------------|
| "Partnership opportunity!" | Screams spam |
| "Can I get 15 minutes?" | Asking for too much upfront |
| "RE: Our conversation" | Deceptive, breaks trust |
| "Increase your revenue by 300%" | Unbelievable claim |
| "FREE demo of..." | Marketing language, triggers spam filter |
| Long subject lines (8+ words) | Get truncated on mobile |

## The Follow-Up Sequence

Most prospects do not respond to the first email. A structured follow-up sequence is essential. Each touch should add value or change the angle, not just repeat the original message.

### Day-by-Day Sequence

#### Day 1: The Referral Email

Send the referral email template above. This is your primary outreach.

#### Day 3: First Follow-Up

**Subject:** RE: Quick question

> Hi [First Name],
>
> I wanted to follow up on my note from earlier this week. I'm trying to connect with the person at [Company] who handles [specific area].
>
> Would you be the right person, or could you point me in the right direction?
>
> Thanks,
> [Your name]

**Purpose:** Gentle reminder. Many people intend to respond but forget.

#### Day 7: Second Follow-Up (Different Angle)

**Subject:** RE: Quick question

> Hi [First Name],
>
> I know you're busy, so I'll be brief. I noticed [Company] recently [specific trigger event: new product launch, funding round, job posting, news article].
>
> We've helped [similar company] with [specific result] and I thought there might be a fit.
>
> Is there someone on your team I should connect with?
>
> [Your name]

**Purpose:** Demonstrate research and relevance. The trigger event shows this is not a mass email.

#### Day 14: Break-Up Email

**Subject:** Should I close your file?

> Hi [First Name],
>
> I haven't heard back from you, and I don't want to be a pest.
>
> Should I close your file, or would it make sense to connect sometime?
>
> Either way, no hard feelings.
>
> [Your name]

**Purpose:** The break-up email often gets the highest response rate in the sequence because it creates subtle urgency and shows respect for their time.

#### Day 30: Re-Engagement

**Subject:** Thought of you

> Hi [First Name],
>
> I came across [relevant content: article, report, case study] and thought of [Company].
>
> [One sentence about why it's relevant to them.]
>
> Happy to share more if helpful. Is there a good person to connect with?
>
> [Your name]

**Purpose:** Re-engage with value. Enough time has passed that this feels like a fresh touchpoint.

### Sequence Timing Summary

| Day | Email | Goal | Expected Response Rate |
|-----|-------|------|----------------------|
| 1 | Referral email | Get referred to the right person | 5-8% |
| 3 | First follow-up | Gentle reminder | 2-4% |
| 7 | Trigger-event follow-up | Show relevance | 2-3% |
| 14 | Break-up email | Create urgency | 3-5% |
| 30 | Re-engagement | Restart with value | 1-2% |
| **Total** | | **Cumulative** | **9-15%** |

## Personalization at Scale

The challenge is sending 50-100 emails per day while making each feel personal. The solution is tiered personalization.

### Personalization Tiers

| Tier | Effort | When to Use | Example |
|------|--------|-------------|---------|
| **Tier 1: Template** | Low | Large lists, lower-value targets | Standard referral email with company name |
| **Tier 2: Light personalization** | Medium | Mid-value targets | Add industry-specific value prop, reference company size |
| **Tier 3: Deep personalization** | High | Top 50 target accounts | Reference specific news, mutual connections, detailed research |

### Personalization Variables

| Variable | Source | Example |
|----------|--------|---------|
| Company name | CRM / list | "at Acme Corp" |
| Industry | CRM / LinkedIn | "SaaS companies like yours" |
| Company size | CRM / data provider | "growing teams of 200+" |
| Trigger event | News, job postings | "I noticed you just raised a Series B" |
| Mutual connection | LinkedIn | "[Name] suggested I reach out" |
| Competitor mention | Research | "Companies moving off [Competitor]" |
| Specific pain | Job postings, reviews | "Scaling your SDR team" |

## A/B Testing Email Variables

Systematically test and improve your outreach by changing one variable at a time.

### What to Test

| Variable | Test Approach | Sample Size Needed |
|----------|--------------|-------------------|
| Subject line | Two subject lines, same body | 200+ emails per variant |
| Opening line | Different hooks, same email | 200+ emails per variant |
| Value prop | Different angles on your benefit | 200+ emails per variant |
| CTA | "Point me to the right person" vs "Would a quick call make sense?" | 200+ emails per variant |
| Send time | Morning vs afternoon, different days | 500+ emails per variant |
| Sequence length | 4-touch vs 5-touch vs 6-touch | 300+ emails per variant |

**Testing rules:** Run one test at a time to isolate the variable. Run each test for 2-4 weeks. Require statistical significance (do not call a winner after 50 emails). Document results and roll winning variants into the standard sequence.

## Response Handling

Every response requires a different approach. Train SDRs to categorize and handle each type.

### Response Categories

| Category | Example Response | SDR Action |
|----------|-----------------|------------|
| **Positive referral** | "Talk to Jane Smith, she handles that." | Thank them, email Jane with the referral. |
| **Self-identified** | "That's me, tell me more." | Transition to qualification (ANUM). |
| **Interested but not now** | "Check back next quarter." | Add to nurture sequence, set reminder. |
| **Not interested** | "We're all set, thanks." | Respond gracefully, ask if they know anyone else who might benefit. |
| **Objection** | "We already use [Competitor]." | Acknowledge, offer relevant differentiation, ask one question. |
| **Auto-reply / OOO** | "I'm out until [date]." | Re-send after their return date. |
| **Negative / hostile** | "Stop emailing me." | Apologize, remove from sequence immediately. Comply with unsubscribe. |

### Response Templates

**After a positive referral:**

> Thanks so much, [First Name]. I really appreciate the help.
>
> Hi [Referred Name], [Original Contact] suggested I reach out to you. [One sentence about why.]
>
> Would you have 15 minutes this week for a quick conversation?

**After "not interested":**

> Completely understand, [First Name]. Thanks for letting me know.
>
> Out of curiosity, is there anything on the horizon that might make this relevant in the future? Happy to reconnect down the road if timing changes.

## Tools and Technology

| Category | Tools | Purpose |
|----------|-------|---------|
| **Email sequencing** | Outreach, Salesloft, Apollo, Instantly | Automate multi-step sequences |
| **Contact data** | ZoomInfo, Apollo, Clearbit, Lusha | Find emails and phone numbers |
| **CRM** | Salesforce, HubSpot | Track accounts and opportunities |
| **LinkedIn** | Sales Navigator | Research accounts, find contacts |
| **Deliverability** | Lemwarm, Mailreach | Warm up accounts, maintain sender reputation |
| **Scheduling** | Calendly, Chili Piper | Reduce friction in booking meetings |

### Deliverability Checklist

- [ ] Use a dedicated sending domain (not your primary company domain)
- [ ] Set up SPF, DKIM, and DMARC records
- [ ] Warm up new email accounts for 2-3 weeks before full volume
- [ ] Keep daily send volume under 100 per mailbox
- [ ] Monitor bounce rate (under 3%) and spam complaint rate (under 0.1%)
- [ ] Remove hard bounces immediately
- [ ] Rotate email accounts across SDRs

## Metrics: What Good Looks Like

### Email Performance Benchmarks

| Metric | Poor | Average | Good | Excellent |
|--------|------|---------|------|-----------|
| Open rate | < 30% | 30-45% | 45-60% | > 60% |
| Response rate (full sequence) | < 5% | 5-9% | 9-15% | > 15% |
| Positive response rate | < 2% | 2-5% | 5-8% | > 8% |
| Meeting booked rate | < 1% | 1-3% | 3-5% | > 5% |
| Bounce rate | > 5% | 3-5% | 1-3% | < 1% |
| Unsubscribe / spam rate | > 1% | 0.5-1% | 0.1-0.5% | < 0.1% |

### SDR Activity Benchmarks

| Metric | Daily | Weekly | Monthly |
|--------|-------|--------|---------|
| New emails sent | 50-100 | 250-500 | 1,000-2,000 |
| Follow-up emails | 30-50 | 150-250 | 600-1,000 |
| Responses handled | 5-15 | 25-75 | 100-300 |
| Calls made | 10-30 | 50-150 | 200-600 |
| Meetings booked | 1-2 | 3-5 | 10-20 |
| Qualified opportunities | - | 2-4 | 10-20 |

## Common Email Mistakes and Fixes

| Mistake | Fix |
|---------|-----|
| Email is too long (150+ words) | Cut to under 100 words |
| Pitching in the first email | Ask for a referral only, save the pitch for the call |
| Generic value prop | Name their industry, company size, or specific pain |
| Multiple CTAs | One ask per email: "Who should I talk to?" |
| No follow-up sequence | Always run the full 5-touch sequence |
| Sending from marketing domain | Use a separate sending domain |
| Same email to all personas | Create persona-specific templates |
| Not tracking metrics | Review response rates weekly, test monthly |
| Fake personalization | Only reference things you actually verified |
| Sending at bad times | Test send times; Tuesday-Thursday mornings tend to perform best |


<!-- ============================================================ -->
<!-- FILE: references/lead-types.md -->

# The Three Lead Types: Seeds, Nets, and Spears

Not all leads are created equal. Aaron Ross identifies three fundamentally different lead types, each with distinct economics, timelines, and management strategies. Companies that treat all leads the same waste resources and create unpredictable revenue. This guide provides a deep dive into cultivating each type and building the right mix for your stage.

## Seeds: Organic and Referral-Driven Growth

Seeds are the highest-converting, lowest-cost leads, but they take the longest to cultivate. They come from word-of-mouth, customer referrals, organic search, and community reputation.

### Why Seeds Convert Best

- Built-in trust from the referral source
- The prospect already understands your value proposition
- Shorter sales cycles (30-50% faster than spears)
- Higher average deal sizes (warm introductions reduce price sensitivity)
- Lower churn (referred customers stay 18-37% longer on average)

### Seed Cultivation Strategies

| Strategy | Description | Timeline to Impact |
|----------|-------------|-------------------|
| **Customer referral program** | Structured ask with incentives at key moments | 3-6 months |
| **NPS follow-up** | Ask promoters (9-10 scores) for introductions | 1-3 months |
| **Customer advisory board** | Engaged customers become advocates | 6-12 months |
| **Community building** | Slack groups, events, user groups | 6-18 months |
| **Content from customers** | Case studies, webinars, co-marketing | 3-6 months |
| **Partner referrals** | Complementary vendors refer to you | 3-9 months |

### When to Ask for Referrals

The best moments to request a referral:

1. **After a successful onboarding milestone** (customer achieved first value)
2. **After a positive support interaction** (you solved their problem fast)
3. **After a QBR with strong metrics** (ROI is clear and documented)
4. **After an NPS score of 9 or 10** (they just told you they would recommend you)
5. **After a renewal or expansion** (they voted with their wallet)

### Real-World Seed Example: Dropbox

Dropbox built its early growth almost entirely on Seeds. Their referral program offered free storage to both the referrer and the invitee. This two-sided incentive drove a 60% increase in signups. By 2010, 35% of daily signups came from referrals. Dropbox scaled from 100K to 4M users in 15 months primarily through seed-driven viral loops.

### Common Seed Mistakes

- Asking for referrals too early (before the customer has seen value)
- No structured referral program (relying on organic only)
- Not tracking referral sources to understand which customers refer best
- Ignoring Seeds because they "just happen" — they need cultivation

## Nets: Inbound Marketing Campaigns

Nets are marketing-generated leads that come from casting a wide net — content marketing, paid ads, SEO, webinars, events. They produce medium-quality leads at medium cost.

### Net Channel Strategies

| Channel | Best For | Lead Quality | Cost | Time to Impact |
|---------|----------|-------------|------|---------------|
| **SEO / Content marketing** | Long-term pipeline | Medium-High | Low (time-intensive) | 6-12 months |
| **Paid search (Google Ads)** | High-intent capture | High | High | Immediate |
| **Paid social (LinkedIn)** | Targeted B2B audiences | Medium | Medium-High | 1-3 months |
| **Webinars** | Education-stage leads | Medium | Medium | 1-2 months |
| **Trade shows / Events** | Relationship building | Variable | Very High | 1-6 months |
| **Email marketing** | Nurturing existing contacts | Medium | Low | 1-3 months |
| **Partner co-marketing** | Shared audiences | Medium-High | Medium | 2-4 months |

### Real-World Net Example: HubSpot

HubSpot pioneered inbound marketing as its own Net strategy. By publishing thousands of blog posts, free tools (Website Grader), and certification courses, HubSpot generated millions of monthly visitors and tens of thousands of inbound leads. Their content-first approach kept CAC low while building brand authority, and the free CRM tier served as a massive Net that captured leads who self-qualified by using the product.

### Inbound Lead Qualification

Not all inbound leads are ready for sales. The MDR (Market Development Rep) role exists to separate signal from noise.

**MDR qualification checklist:**

- [ ] Does the lead match your ICP (company size, industry, geography)?
- [ ] Did they take a high-intent action (demo request, pricing page, trial)?
- [ ] Is there a real person with a business email?
- [ ] Can you identify a plausible use case?
- [ ] Is the timing right (or is this a long-term nurture)?

### Net Metrics to Track

- Cost per lead (CPL) by channel
- Lead-to-MQL conversion rate
- MQL-to-SQL conversion rate
- SQL-to-closed-won rate
- Customer acquisition cost (CAC) by channel
- Time from first touch to closed deal

## Spears: Outbound Prospecting

Spears are targeted outbound efforts — specific accounts and contacts pursued through Cold Calling 2.0. They are the most predictable lead type because you control the volume.

### Why Spears Create Predictability

1. **You choose the targets** — no waiting for leads to find you
2. **Volume is controllable** — hire more SDRs, send more emails
3. **Pipeline math works** — conversion rates stabilize over time
4. **You reach companies that don't know they need you yet**
5. **Faster market feedback** — you learn what resonates quickly

### Systematic Spear Approach

| Phase | Activity | Output |
|-------|----------|--------|
| **1. Define ICP** | Identify ideal company and buyer persona | Target account list |
| **2. Build lists** | Research accounts, find contacts | 200-500 accounts per SDR per quarter |
| **3. Craft messaging** | Write referral email templates | 3-5 email variations |
| **4. Execute sequences** | Send Cold Calling 2.0 emails | 50-100 emails per SDR per day |
| **5. Handle responses** | Qualify, book meetings | 10-20 qualified opps per SDR per month |
| **6. Optimize** | A/B test, refine ICP, improve messaging | Continuously improving conversion |

### Real-World Spear Example: Salesforce (Early Days)

Salesforce built its initial customer base through disciplined outbound. Aaron Ross himself joined Salesforce and created the Cold Calling 2.0 methodology there. A team of SDRs sent targeted referral-style emails to VP-level contacts at mid-market companies, generating $100M in incremental pipeline. This outbound engine became the model for the entire SaaS industry's SDR-driven growth playbook.

### Common Spear Mistakes

- Spraying generic emails to untargeted lists
- Targeting too broadly (no clear ICP)
- Not following up enough (most deals require 5+ touches)
- Measuring emails sent instead of qualified opportunities created
- Having AEs do their own prospecting instead of dedicated SDRs

## Investment Allocation Framework

The right mix of Seeds, Nets, and Spears depends on your company stage, deal size, and growth targets.

### Recommended Allocation by Company Stage

| Stage | Revenue | Seeds | Nets | Spears | Rationale |
|-------|---------|-------|------|--------|-----------|
| **Pre-product-market fit** | <$1M ARR | 60% | 30% | 10% | Lean on founder relationships and early adopters |
| **Early growth** | $1M-$5M ARR | 40% | 30% | 30% | Begin building outbound alongside inbound |
| **Growth** | $5M-$20M ARR | 25% | 35% | 40% | Scale outbound aggressively; inbound matures |
| **Scale** | $20M-$100M ARR | 20% | 35% | 45% | Outbound is primary growth engine |
| **Enterprise** | $100M+ ARR | 20% | 30% | 50% | Account-based, high-value spear strategies |

### Allocation by Deal Size

| Average Deal Size | Seeds | Nets | Spears |
|-------------------|-------|------|--------|
| **< $5K ACV** | 20% | 60% | 20% |
| **$5K - $25K ACV** | 25% | 35% | 40% |
| **$25K - $100K ACV** | 25% | 25% | 50% |
| **> $100K ACV** | 30% | 15% | 55% |

Larger deals justify the higher cost-per-lead of outbound because the payoff per conversion is much larger.

## Measuring Lead Type Effectiveness

Track these metrics separately for each lead type to understand your true economics.

### Comparison Dashboard

| Metric | Seeds | Nets | Spears |
|--------|-------|------|--------|
| Volume per month | | | |
| Cost per lead | | | |
| Lead-to-opportunity rate | | | |
| Opportunity-to-close rate | | | |
| Average deal size | | | |
| Sales cycle length | | | |
| LTV of customers acquired | | | |
| CAC | | | |
| LTV:CAC ratio | | | |

### Benchmarks

| Metric | Seeds | Nets | Spears |
|--------|-------|------|--------|
| Lead-to-opp conversion | 20-40% | 5-15% | 3-10% |
| Opp-to-close rate | 40-60% | 20-35% | 15-30% |
| Average sales cycle | 20-45 days | 30-60 days | 45-90 days |
| Typical LTV:CAC | 8-15:1 | 3-6:1 | 2-5:1 |

## Common Mistake: Over-Reliance on One Type

### Signs You Are Over-Reliant on Seeds

- Revenue is unpredictable and lumpy
- Growth stalls when referrals slow down
- No systematic process to generate new business
- You cannot forecast next quarter's pipeline

### Signs You Are Over-Reliant on Nets

- High marketing spend with declining ROI
- Long sales cycles because leads are not sales-ready
- Marketing and sales blame each other for poor conversion
- You attract lots of tire-kickers

### Signs You Are Over-Reliant on Spears

- Very high CAC
- SDR team burns out from constant rejection
- Pipeline collapses if SDRs leave or underperform
- No organic growth or brand pull

**The fix is always balance.** Audit your current mix, compare to the benchmarks above, and shift investment toward the underweighted type.

## Lead Type Strategy Planning Template

Use this template to plan your lead type strategy for the next quarter.

### Current State Assessment

| Question | Answer |
|----------|--------|
| Current ARR | |
| Average deal size | |
| Current lead type mix (% of pipeline from each) | Seeds: __ % Nets: __ % Spears: __ % |
| Which type converts best? | |
| Which type is most expensive? | |
| Which type has the shortest cycle? | |
| What is your target mix based on stage? | Seeds: __ % Nets: __ % Spears: __ % |

### Gap Analysis

| Lead Type | Current % | Target % | Gap | Action to Close Gap |
|-----------|-----------|----------|-----|---------------------|
| Seeds | | | | |
| Nets | | | | |
| Spears | | | | |

### 90-Day Action Plan

**Seeds:**
- [ ] Launch or improve customer referral program
- [ ] Identify top 10 customers most likely to refer
- [ ] Build NPS follow-up workflow
- [ ] Schedule QBRs with referral asks

**Nets:**
- [ ] Audit channel ROI — double down on top 2 channels
- [ ] Kill or reduce spend on lowest-performing channel
- [ ] Ensure MDR is qualifying inbound effectively
- [ ] Set up lead scoring to route high-intent leads faster

**Spears:**
- [ ] Define or refine ICP
- [ ] Build target account list (200-500 per SDR)
- [ ] Hire or allocate SDR capacity to match pipeline math
- [ ] Implement Cold Calling 2.0 email sequences
- [ ] Set up weekly SDR metrics review

### Quarterly Review Questions

1. Did our actual lead mix match our target?
2. Which type outperformed or underperformed expectations?
3. How did conversion rates change for each type?
4. What is our cost per opportunity by lead type?
5. Should we shift allocation for next quarter?


<!-- ============================================================ -->
<!-- FILE: references/metrics.md -->

# Sales Development Metrics and Dashboard Design

What gets measured gets managed. A well-designed metrics dashboard turns sales development from guesswork into a data-driven machine. This guide covers every metric you need to track, how to organize them into a dashboard, benchmark targets by company stage, and the most common measurement mistakes.

## Metric Categories

Sales development metrics fall into four categories. Each tells a different story, and you need all four for a complete picture.

| Category | What It Measures | Time Horizon | Purpose |
|----------|-----------------|--------------|---------|
| **Leading indicators** | Activity and effort | Daily/Weekly | Predict future pipeline |
| **Pipeline indicators** | Funnel progression | Weekly/Monthly | Track pipeline health |
| **Lagging indicators** | Revenue results | Monthly/Quarterly | Measure business outcomes |
| **Efficiency indicators** | Return on investment | Quarterly/Annual | Optimize resource allocation |

## Leading Indicators: Activity Metrics

Leading indicators tell you whether the team is doing enough of the right activities. They predict pipeline 30-90 days out.

### Activity Metrics Dashboard

| Metric | Definition | How to Calculate | Cadence |
|--------|-----------|-----------------|---------|
| **Emails sent** | Total outbound emails (new + follow-up) | Count from sequencing tool | Daily |
| **New sequences started** | New prospects entered into a sequence | Count from sequencing tool | Daily |
| **Calls made** | Outbound call attempts | Count from dialer or CRM | Daily |
| **Conversations** | Calls that connected with a live person | Count from dialer logs | Daily |
| **Responses received** | Email replies (positive, negative, referral) | Count from sequencing tool | Daily |
| **Response rate** | Responses / Emails sent | Percentage | Weekly |
| **Positive response rate** | Positive responses / Total responses | Percentage | Weekly |
| **LinkedIn touches** | Connection requests, InMails, profile views | Count from Sales Navigator | Weekly |

### Activity Benchmarks

| Metric | Per SDR Per Day | Per SDR Per Week | Per SDR Per Month |
|--------|----------------|-----------------|-------------------|
| Emails sent (new + follow-up) | 50-100 | 250-500 | 1,000-2,000 |
| New sequences started | 10-25 | 50-125 | 200-500 |
| Calls made | 15-30 | 75-150 | 300-600 |
| Conversations | 3-8 | 15-40 | 60-160 |
| Responses received | 5-15 | 25-75 | 100-300 |

### When Activity Metrics Are Misleading

Activity metrics are necessary but not sufficient. High activity with poor results means:

- Targeting the wrong ICP (lots of emails, few responses)
- Poor email quality (high send volume, low response rate)
- Weak qualification (many meetings, few qualified opps)
- Bad data (high bounce rates eating into effective volume)

Always pair activity metrics with conversion metrics to understand quality.

## Pipeline Indicators: Funnel Progression

Pipeline indicators track how prospects move through the funnel. They tell you whether activity is translating into business.

### Pipeline Metrics Dashboard

| Metric | Definition | How to Calculate | Cadence |
|--------|-----------|-----------------|---------|
| **Meetings booked** | Discovery or qualification calls scheduled | Count from CRM/calendar | Weekly |
| **Meetings held** | Meetings that actually happened (not no-shows) | Count from CRM | Weekly |
| **No-show rate** | Booked meetings where prospect did not attend | No-shows / Booked meetings | Weekly |
| **Qualified opportunities** | Meetings that passed ANUM criteria | Count from CRM (stage change) | Weekly |
| **Qualification rate** | Meetings that became qualified opps | Qualified opps / Meetings held | Monthly |
| **Pipeline value created** | Dollar value of new qualified opportunities | Sum of opp amounts | Monthly |
| **Pipeline coverage** | Pipeline / Quota | Ratio | Weekly |
| **Handoff acceptance rate** | % of SDR-qualified opps accepted by AEs | Accepted / Passed | Monthly |

### Pipeline Benchmarks

| Metric | Poor | Average | Good | Excellent |
|--------|------|---------|------|-----------|
| Meetings booked per SDR/month | < 8 | 8-12 | 12-18 | > 18 |
| No-show rate | > 30% | 20-30% | 10-20% | < 10% |
| Qualification rate | < 30% | 30-45% | 45-60% | > 60% |
| Pipeline coverage (AE) | < 2x | 2-3x | 3-4x | > 4x |
| Handoff acceptance rate | < 70% | 70-80% | 80-90% | > 90% |

### Reducing No-Shows

No-shows waste SDR and AE time. Typical fixes:

| Tactic | Expected Impact |
|--------|----------------|
| Send calendar invite with clear agenda immediately | -10-15% no-shows |
| Confirmation email 24 hours before | -5-10% no-shows |
| SMS or chat reminder 1 hour before | -5-10% no-shows |
| Allow easy rescheduling (not just cancel) | -5% no-shows |
| Qualify interest level before booking | -10% no-shows |

## Lagging Indicators: Revenue Results

Lagging indicators measure actual business outcomes. They are the ultimate scorecard but arrive too late to change course in real time.

### Revenue Metrics Dashboard

| Metric | Definition | How to Calculate | Cadence |
|--------|-----------|-----------------|---------|
| **Revenue closed (from outbound)** | Closed-won ARR from SDR-sourced pipeline | Sum of closed-won opp amounts | Monthly |
| **Win rate** | % of qualified opps that close | Closed-won / Total qualified opps | Monthly |
| **Average deal size** | Mean revenue per closed deal | Total revenue / Number of deals | Monthly |
| **Sales cycle length** | Days from opp creation to close | Average days for closed deals | Monthly |
| **Revenue per SDR** | Revenue attributable to each SDR | Closed revenue / SDR headcount | Quarterly |
| **Quota attainment** | Actual vs. target performance | Actual / Quota | Monthly |

### Revenue Benchmarks

| Metric | Early Stage | Growth Stage | Scale Stage |
|--------|------------|-------------|-------------|
| Win rate | 15-20% | 20-30% | 25-35% |
| Average sales cycle | 45-90 days | 30-60 days | 30-75 days |
| Revenue per SDR per year | $200K-$500K | $500K-$1M | $800K-$2M |
| SDR quota attainment (team avg) | 60-75% | 70-85% | 75-90% |

## Efficiency Metrics: Return on Investment

Efficiency metrics tell you whether your sales development investment is generating healthy returns.

### Efficiency Metrics Dashboard

| Metric | Definition | How to Calculate | Target |
|--------|-----------|-----------------|--------|
| **Cost per opportunity** | Fully loaded cost to generate one qualified opp | Total SDR cost / Qualified opps | Varies by ACV |
| **Cost per closed deal** | Fully loaded cost to generate one closed deal | Total SDR cost / Closed deals | < 20% of ACV |
| **Customer Acquisition Cost (CAC)** | Full cost to acquire a customer | (Sales + Marketing cost) / New customers | Depends on LTV |
| **LTV:CAC ratio** | Lifetime value vs. acquisition cost | Customer LTV / CAC | > 3:1 |
| **CAC payback period** | Months to recoup acquisition cost | CAC / Monthly gross margin per customer | < 18 months |
| **Magic number** | Revenue efficiency of sales spend | Net new ARR / Sales & Marketing spend (prior quarter) | > 0.75 |

### Efficiency Benchmarks by Deal Size

| Deal Size (ACV) | Target Cost per Opp | Target LTV:CAC | Target Payback |
|-----------------|--------------------|---------|----|
| < $5K | $50-$200 | 3-5:1 | 6-12 months |
| $5K - $25K | $200-$800 | 3-5:1 | 12-18 months |
| $25K - $100K | $500-$2,000 | 4-6:1 | 12-24 months |
| > $100K | $1,000-$5,000 | 5-8:1 | 18-30 months |

## Dashboard Cadence

Different metrics require different review rhythms. Over-reviewing lagging indicators is pointless; under-reviewing leading indicators means you miss problems until it is too late.

### Daily Dashboard (SDR Manager + SDRs)

| Metric | Purpose |
|--------|---------|
| Emails sent today | Is the team active? |
| Responses received today | Are emails generating interest? |
| Meetings booked today | Is the pipeline growing? |
| Calls made today | Are follow-ups happening? |

**Format:** Simple leaderboard visible to the team. Quick stand-up at start or end of day.

### Weekly Dashboard (SDR Manager + VP Sales)

| Metric | Purpose |
|--------|---------|
| Emails sent this week (per SDR) | Volume tracking by individual |
| Response rate this week | Email quality indicator |
| Meetings booked this week | Pipeline generation |
| Meetings held / no-show rate | Meeting quality |
| Qualified opportunities this week | Funnel conversion |
| Pipeline coverage for AEs | Enough pipeline to hit quota? |

**Format:** Dashboard in CRM or BI tool. Reviewed in weekly team meeting.

### Monthly Dashboard (VP Sales + Leadership)

| Metric | Purpose |
|--------|---------|
| Qualified opportunities (month) | Pipeline created |
| Pipeline value created | Dollar value of new pipeline |
| Revenue closed from outbound | Business results |
| Win rate | Closing efficiency |
| Average deal size | Deal quality |
| SDR quota attainment | Team performance |
| Cost per opportunity | Efficiency |

**Format:** Slide or report shared with leadership. Deep dive on trends and actions.

### Quarterly Dashboard (Executive / Board)

| Metric | Purpose |
|--------|---------|
| Total outbound revenue | Business impact |
| LTV:CAC ratio | Investment efficiency |
| CAC payback period | Cash flow impact |
| Magic number | Sales efficiency |
| Pipeline math accuracy | Forecasting reliability |
| SDR headcount and ramp | Team scaling |

**Format:** Board-level summary with trends over multiple quarters.

## Setting Targets and Quotas

### Quota-Setting Process

1. **Start with the revenue goal** (top-down from leadership)
2. **Run pipeline math** to determine opportunities needed
3. **Divide by SDR headcount** (accounting for ramp)
4. **Sanity-check against benchmarks** (is the per-SDR number achievable?)
5. **Build in a buffer** (set team targets 10-15% above company need)

### Quota Guidelines

| Principle | Explanation |
|-----------|-------------|
| **50-70% of SDRs should hit quota** | If everyone hits, quota is too low. If nobody hits, quota is too high. |
| **Quota should feel achievable but stretching** | Top performers should be at 120-150%. |
| **Quotas should be outcome-based** | Qualified opportunities, not emails sent. |
| **New hires get ramped quotas** | Month 1: 0%, Month 2: 25-40%, Month 3: 50-75%, Month 4: 100%. |
| **Review and adjust quarterly** | As conversion rates change, quotas should change. |

## Dashboard Template Layout

### Recommended Layout for a Sales Development Dashboard

```
+-------------------------------------------------------+
|  SALES DEVELOPMENT DASHBOARD — [Month, Year]           |
+-------------------------------------------------------+
|                                                         |
|  TEAM SUMMARY                                           |
|  +----------+-----------+--------+--------+---------+   |
|  | SDR Name | Emails    | Resp.  | Mtgs   | Qual.   |   |
|  |          | Sent      | Rate   | Booked | Opps    |   |
|  +----------+-----------+--------+--------+---------+   |
|  | SDR 1    |           |        |        |         |   |
|  | SDR 2    |           |        |        |         |   |
|  | SDR 3    |           |        |        |         |   |
|  | TOTAL    |           |        |        |         |   |
|  +----------+-----------+--------+--------+---------+   |
|                                                         |
|  FUNNEL CONVERSION                                      |
|  Emails → Responses → Meetings → Qual. Opps → Closed   |
|  [____] → [______] → [_______] → [________] → [____]   |
|   100%      10%         33%          50%        25%     |
|                                                         |
|  PIPELINE HEALTH                                        |
|  Pipeline value created: $____                          |
|  Pipeline coverage: ____x                               |
|  Meetings next week: ____                               |
|                                                         |
|  EFFICIENCY                                             |
|  Cost per opp: $____                                    |
|  Revenue per SDR: $____                                 |
|  LTV:CAC: ____:1                                        |
+-------------------------------------------------------+
```

## Common Metric Mistakes

| Mistake | Why It Is a Problem | Fix |
|---------|--------------------|----|
| **Tracking activity only** | High email volume with zero qualified opps is not success | Always pair activity with conversion and outcome metrics |
| **Vanity metrics** | Open rates feel good but do not generate revenue | Focus on response rate, meetings, qualified opps |
| **No attribution** | Cannot tell which SDR or campaign generated which deal | Ensure CRM tracks opportunity source, SDR, and campaign |
| **Lagging-only review** | By the time revenue misses, it is too late to fix | Review leading indicators daily and weekly |
| **Comparing SDRs unfairly** | New SDR vs. tenured SDR is not apples-to-apples | Segment metrics by ramp stage and tenure |
| **Ignoring data quality** | Bad CRM data means bad dashboards | Require SDRs to log activities in real time; audit weekly |
| **Too many metrics** | Dashboard overload leads to analysis paralysis | Focus on 5-7 metrics per cadence level, not 30 |
| **No trend tracking** | A single month tells you nothing about direction | Always show metrics as trends over 3-6 months minimum |
| **Not sharing metrics** | SDRs who cannot see their numbers cannot improve | Make the dashboard visible and transparent to the team |
| **Inconsistent definitions** | "Qualified opportunity" means different things to different people | Document metric definitions and ensure everyone uses them |


<!-- ============================================================ -->
<!-- FILE: references/pipeline-math.md -->

# Pipeline Math: Revenue Modeling from Goal Backward

Pipeline math is the engine of predictable revenue. By working backward from a revenue target, you can calculate exactly how many emails, prospects, opportunities, and deals you need, and how many SDRs and AEs are required to hit the number. This guide walks through the formula, benchmarks, capacity planning, scenario modeling, and common mistakes.

## The Pipeline Math Formula

Start with revenue. Work backward to activity.

```
Revenue Goal
  / Average Deal Size
  = Deals Needed
    / Win Rate
    = Opportunities Needed
      / Qualification Rate
      = Prospects (Meetings) Needed
        / Meeting Book Rate
        = Responses Needed
          / Response Rate
          = Emails Needed
            / Emails per SDR per Month
            = SDRs Needed
```

### Worked Example

**Goal:** $2M in new ARR this year from outbound.

| Step | Metric | Value | Calculation |
|------|--------|-------|-------------|
| Revenue goal | Target ARR | $2,000,000 | Given |
| Average deal size | ACV | $25,000 | Given |
| Deals needed | Closed-won | 80 | $2M / $25K |
| Win rate | Opportunity to close | 25% | Historical data |
| Opportunities needed | Qualified opps | 320 | 80 / 0.25 |
| Qualification rate | Meeting to qualified opp | 50% | Historical data |
| Meetings needed | Discovery calls | 640 | 320 / 0.50 |
| Meeting book rate | Response to meeting | 33% | Historical data |
| Responses needed | Email replies | 1,940 | 640 / 0.33 |
| Response rate | Email to response | 10% | Historical data |
| Emails needed | Total outbound | 19,400 | 1,940 / 0.10 |
| Emails per SDR per year | Capacity | 6,000 | ~500/month x 12 |
| SDRs needed | Headcount | 3.2 (round to 4) | 19,400 / 6,000 |

**Result:** You need approximately 4 SDRs to generate $2M in new outbound ARR.

## Capacity Planning

### SDR Capacity

| Variable | Conservative | Standard | Aggressive |
|----------|-------------|----------|------------|
| Emails per day | 40 | 75 | 100 |
| Working days per month | 20 | 21 | 22 |
| Emails per month | 800 | 1,575 | 2,200 |
| Ramp time (new SDR) | 4 months | 3 months | 2 months |
| Productive months per year | 9 | 10 | 11 |
| Effective annual email capacity | 7,200 | 15,750 | 24,200 |

### AE Capacity

| Variable | Conservative | Standard | Aggressive |
|----------|-------------|----------|------------|
| Active deals at once | 10 | 15 | 20 |
| Average sales cycle | 90 days | 60 days | 45 days |
| Deals per quarter | 10 | 15 | 20 |
| Win rate | 20% | 25% | 30% |
| Closed deals per quarter | 2 | 3.75 | 6 |
| Closed deals per year | 8 | 15 | 24 |

### SDR:AE Ratio Calculation

Match SDR output to AE capacity.

**Formula:**

```
Qualified Opps per SDR per month / Opps an AE can handle per month = SDR:AE ratio
```

**Example:**
- SDR generates 15 qualified opps/month
- AE can manage 8 new opps/month (given deal complexity)
- Ratio: 15/8 = roughly 2 SDRs per AE

## Benchmark Conversion Rates

### By Industry

| Industry | Response Rate | Meeting Rate | Opp Rate | Win Rate |
|----------|-------------|-------------|----------|----------|
| SaaS (SMB) | 10-15% | 30-40% | 40-50% | 20-30% |
| SaaS (Mid-market) | 8-12% | 25-35% | 40-55% | 20-25% |
| SaaS (Enterprise) | 5-10% | 20-30% | 45-60% | 15-25% |
| Professional Services | 8-12% | 30-40% | 35-45% | 25-35% |
| Financial Services | 5-8% | 20-30% | 40-50% | 20-30% |
| Healthcare / Life Sciences | 4-8% | 15-25% | 35-45% | 15-25% |

### By Deal Size

| Deal Size (ACV) | Response Rate | Meeting-to-Opp | Win Rate | Avg Cycle |
|-----------------|-------------|----------------|----------|-----------|
| < $5K | 10-15% | 40-50% | 25-35% | 15-30 days |
| $5K - $25K | 8-12% | 35-45% | 20-30% | 30-60 days |
| $25K - $100K | 6-10% | 30-40% | 15-25% | 60-120 days |
| $100K - $500K | 4-8% | 25-35% | 10-20% | 90-180 days |
| > $500K | 3-6% | 20-30% | 8-15% | 120-360 days |

## Pipeline Velocity

Pipeline velocity measures how fast revenue moves through your pipeline. It combines four key variables into a single number.

### Pipeline Velocity Formula

```
Pipeline Velocity = (Number of Opportunities x Average Deal Size x Win Rate) / Sales Cycle Length (days)
```

**Example:**
- 50 opportunities in pipeline
- $30K average deal size
- 25% win rate
- 60-day average sales cycle

```
Velocity = (50 x $30,000 x 0.25) / 60 = $6,250 per day
```

### How to Improve Pipeline Velocity

| Lever | Action | Impact |
|-------|--------|--------|
| **More opportunities** | Hire SDRs, improve response rate | Increases numerator |
| **Larger deals** | Move upmarket, improve packaging | Increases numerator |
| **Higher win rate** | Better qualification, stronger demos | Increases numerator |
| **Shorter cycle** | Faster follow-up, reduce friction, multi-thread | Decreases denominator |

Each lever is independently valuable. Improving all four compounds the effect dramatically.

### Velocity Benchmarks

| Segment | Typical Velocity ($/day) |
|---------|------------------------|
| SMB SaaS | $2,000 - $8,000 |
| Mid-market SaaS | $5,000 - $20,000 |
| Enterprise SaaS | $10,000 - $50,000 |

## Scenario Planning

Never rely on a single forecast. Build three scenarios to bracket your expectations.

### Three-Scenario Model

| Variable | Conservative | Realistic | Optimistic |
|----------|-------------|-----------|------------|
| Response rate | 7% | 10% | 14% |
| Meeting book rate | 25% | 33% | 40% |
| Qualification rate | 40% | 50% | 60% |
| Win rate | 18% | 25% | 32% |
| Average deal size | $20K | $25K | $30K |
| SDR ramp time | 4 months | 3 months | 2 months |

### Scenario Output (Goal: $2M ARR, 4 SDRs)

| Metric | Conservative | Realistic | Optimistic |
|--------|-------------|-----------|------------|
| Emails sent (annual) | 48,000 | 48,000 | 48,000 |
| Responses | 3,360 | 4,800 | 6,720 |
| Meetings booked | 840 | 1,584 | 2,688 |
| Qualified opportunities | 336 | 792 | 1,613 |
| Deals closed | 60 | 198 | 516 |
| Revenue generated | $1.2M | $4.95M | $15.5M |

This example shows how small improvements in each conversion rate compound into massive differences in outcome. Even the conservative scenario may over- or under-perform depending on ICP accuracy and email quality.

### How to Use Scenarios

1. **Plan headcount to the conservative scenario** so you do not over-hire.
2. **Set quotas to the realistic scenario** so targets feel achievable.
3. **Share the optimistic scenario to motivate** and show what excellent execution produces.
4. **Update scenarios monthly** as you gather actual conversion data.

## Pipeline Math Spreadsheet Template

Build this spreadsheet to model your pipeline math. Each column represents one variable.

### Column-by-Column Guide

| Column | Description | Source | Example |
|--------|-------------|--------|---------|
| A: Revenue Goal | Annual outbound revenue target | Leadership / board | $2,000,000 |
| B: Average Deal Size | Historical or target ACV | CRM data | $25,000 |
| C: Deals Needed | A / B | Calculated | 80 |
| D: Win Rate | Historical close rate | CRM data | 25% |
| E: Opportunities Needed | C / D | Calculated | 320 |
| F: Qualification Rate | % of meetings that become opps | CRM data | 50% |
| G: Meetings Needed | E / F | Calculated | 640 |
| H: Meeting Book Rate | % of responses that book meetings | Sequence data | 33% |
| I: Responses Needed | G / H | Calculated | 1,940 |
| J: Response Rate | % of emails that get a response | Sequence data | 10% |
| K: Emails Needed | I / J | Calculated | 19,400 |
| L: Emails per SDR/Year | Capacity per person | 500/mo x 12 | 6,000 |
| M: SDRs Needed | K / L | Calculated | 3.2 → 4 |
| N: Opps per AE/Year | Capacity per closer | 60/year | 60 |
| O: AEs Needed | E / N | Calculated | 5.3 → 6 |

### Monthly Tracking Sheet

Add a monthly tracking section to compare plan vs. actual:

| Month | Emails (Plan) | Emails (Actual) | Responses (Plan) | Responses (Actual) | Meetings (Plan) | Meetings (Actual) | Opps (Plan) | Opps (Actual) | Revenue (Plan) | Revenue (Actual) |
|-------|--------------|----------------|------------------|-------------------|----------------|-------------------|------------|--------------|----------------|-----------------|
| Jan | | | | | | | | | | |
| Feb | | | | | | | | | | |
| Mar | | | | | | | | | | |

Fill in planned numbers using the pipeline math formula. Update actual numbers weekly. Gaps between plan and actual tell you exactly where the funnel is breaking.

## Common Pipeline Math Mistakes

| Mistake | Why It Hurts | Fix |
|---------|-------------|-----|
| **Using aspirational conversion rates** | Over-estimates pipeline, under-hires SDRs | Use actual historical rates, or industry benchmarks for new teams |
| **Ignoring ramp time** | New SDRs at 0% productivity for months | Factor in 3-4 month ramp; hire ahead of need |
| **Not accounting for churn** | Net revenue is lower than gross | Include churn rate in annual revenue modeling |
| **Treating all deals equally** | A $5K deal is not a $100K deal | Segment pipeline math by deal size tier |
| **Static model** | Conversion rates change as you learn | Update pipeline math monthly with actual data |
| **Forgetting seasonality** | Q4 and summer slowdowns are real | Build monthly targets, not just annual averages |
| **Only counting outbound** | Seeds and nets also generate pipeline | Build separate pipeline math for each lead type, then combine |
| **No pipeline coverage buffer** | If pipeline = quota, you miss quota | Maintain 3-4x pipeline coverage at all times |

## Adjusting Pipeline Math Over Time

Your initial pipeline math model is an educated guess. It becomes accurate through iteration.

### Month 1-3: Baseline

- Use industry benchmarks for conversion rates
- Track actual numbers against predictions
- Do not panic if actuals diverge from plan (they will)
- Collect data; do not change the model yet

### Month 4-6: First Adjustment

- Replace benchmark conversion rates with your actual data
- Identify the weakest conversion step (biggest drop-off)
- Focus improvement efforts on that step
- Recalculate SDR and AE headcount needs

### Month 7-12: Refined Model

- Your conversion rates are now based on 6+ months of data
- Seasonal patterns begin to emerge
- Pipeline math becomes genuinely predictive
- You can forecast next quarter's revenue with 80-90% accuracy

### Ongoing

- Update conversion rates quarterly
- Re-run headcount models every 6 months
- Test new segments, personas, and messaging to improve rates
- Share pipeline math transparently with the team so everyone understands the system

The goal is a model where you can say: "If we send X emails, we will close Y deals worth Z revenue" with confidence. That is predictable revenue.


<!-- ============================================================ -->
<!-- FILE: references/qualification.md -->

# ANUM Qualification Framework

Qualification is the art of determining whether a prospect is worth pursuing. In the Predictable Revenue model, SDRs use the ANUM framework to qualify prospects before passing them to AEs. ANUM stands for Authority, Need, Urgency, and Money. This guide provides a deep dive into each component, a complete discovery question bank, scoring criteria, disqualification techniques, and a comparison with other frameworks.

## Why Qualification Matters

Without qualification, two bad things happen:

1. **AEs waste time on unqualified deals.** Every hour spent on a deal that will never close is an hour not spent on a deal that could.
2. **Pipeline becomes unreliable.** Unqualified opportunities inflate pipeline numbers, making forecasts inaccurate and creating false confidence.

A well-qualified pipeline has higher win rates, shorter sales cycles, and more predictable revenue, which is the entire point.

## The ANUM Framework

| Criteria | Core Question | What You Are Really Asking |
|----------|--------------|---------------------------|
| **A** — Authority | Can this person make or influence the decision? | Will I be talking to someone who can actually say yes? |
| **N** — Need | Do they have the problem we solve? | Is there a real, painful problem driving this? |
| **U** — Urgency | When do they need to solve it? | Will they act now, or is this a "nice to have" for someday? |
| **M** — Money | Can they afford our solution? | Is there budget, and is our price within range? |

### Why ANUM Orders It This Way

Traditional frameworks (like BANT) start with Budget. ANUM starts with Authority because:

- If you are not talking to someone with authority, nothing else matters.
- Need comes second because budget and urgency can be created if the need is strong enough.
- Urgency determines whether this is a now deal or a nurture.
- Money comes last because budget often follows a strong enough need and urgency.

## Authority: Identifying Decision Makers

### Types of Stakeholders

| Role | Description | Influence | Example |
|------|-------------|-----------|---------|
| **Decision maker** | Has final sign-off authority | Highest | VP of Sales, CRO, CEO |
| **Economic buyer** | Controls the budget | High | CFO, VP Finance, Department Head |
| **Champion** | Wants your solution and will advocate internally | High | Director, Senior Manager |
| **Influencer** | Provides input but cannot decide alone | Medium | Team Lead, IC with domain expertise |
| **Gatekeeper** | Controls access to decision makers | Low (but important) | Executive Assistant, Procurement |
| **Blocker** | May oppose the purchase | Negative | IT security, legal, incumbent vendor champion |

### Authority Discovery Questions

1. "Who else would be involved in evaluating a solution like this?"
2. "Walk me through how decisions like this typically get made at [Company]."
3. "If we were to move forward, what would the approval process look like?"
4. "Have you made a purchase like this before? How did that process work?"
5. "Is there anyone else who would need to see a demo or be part of this conversation?"
6. "What is your role in this decision?"

### Navigating Buying Committees

For deals involving multiple stakeholders (common in mid-market and enterprise):

| Step | Action | Purpose |
|------|--------|---------|
| 1 | Map the committee | Identify all stakeholders and their roles |
| 2 | Identify the champion | Find the person who will sell internally for you |
| 3 | Arm the champion | Give them materials, ROI data, and talking points |
| 4 | Multi-thread | Build relationships with 2-3 stakeholders, not just one |
| 5 | Address the blocker | Proactively handle objections from opponents |
| 6 | Align on process | Get agreement on decision timeline and steps |

## Need: Uncovering Real Pain

### Surface Need vs. Deep Need

| Level | Example | Quality |
|-------|---------|---------|
| Surface | "We need better reporting." | Weak — could be nice-to-have |
| Functional | "We cannot track pipeline by SDR, so we do not know who is underperforming." | Moderate — specific but not emotional |
| Impact | "Because we cannot see SDR performance, we have lost two good reps who felt unrecognized, and our pipeline dropped 30% last quarter." | Strong — pain is real, consequences are clear |

Always dig to the impact level. Surface needs do not close deals.

### Need Discovery Questions

1. "What is the biggest challenge your team is facing right now related to [area]?"
2. "How are you handling [process] today?"
3. "What happens when [the problem] occurs? What is the impact?"
4. "How much time does your team spend on [manual process] each week?"
5. "What have you tried so far to solve this?"
6. "Why hasn't that worked?"
7. "If you could wave a magic wand and fix one thing about [area], what would it be?"
8. "What does this problem cost you? In revenue? In time? In people?"
9. "How does this problem affect your team's goals for this quarter?"
10. "Is this a problem your leadership team is aware of and prioritizing?"

### Need Scoring

| Signal | Score | Interpretation |
|--------|-------|---------------|
| Active pain, actively looking for solutions | Strong | They are in buying mode |
| Problem acknowledged but not actively solving | Moderate | Needs urgency to become a deal |
| "Nice to have" improvement | Weak | Likely to stall |
| No problem identified | Disqualify | Not a fit right now |

## Urgency: Assessing Timeline

### Compelling Events

A compelling event is an external force that creates a deadline for action. Deals with compelling events close at 2-3x the rate of deals without them.

| Compelling Event | Why It Creates Urgency |
|-----------------|----------------------|
| Contract renewal with existing vendor | Must decide before renewal date |
| New leadership (new VP, CRO, CEO) | New leader wants to make their mark |
| Funding round | Capital to invest, pressure to grow |
| Board mandate | Explicit directive to improve an area |
| Regulatory deadline | Must comply by a specific date |
| Competitive pressure | Competitor is pulling ahead |
| Hiring plan | Building a team that needs tools |
| Fiscal year budget cycle | "Use it or lose it" budget |

### Urgency Discovery Questions

1. "When do you need to have a solution in place?"
2. "Is there a specific event or deadline driving this?"
3. "What happens if you do not solve this in the next 90 days?"
4. "Is this in your plan for this quarter, or is it a future initiative?"
5. "Has your leadership set a timeline for addressing this?"
6. "When does your current contract expire?"
7. "If we could show you value, how quickly could you move forward?"

### Urgency Scoring

| Signal | Score | Interpretation |
|--------|-------|---------------|
| Compelling event within 90 days | Strong | High likelihood of closing this quarter |
| General priority for this quarter | Moderate | May close but could slip |
| "Next year" or "someday" | Weak | Nurture, do not pursue actively |
| No timeline, no compelling event | Very Weak | Likely waste of time |

## Money: Budget Qualification

### How to Talk About Budget Without Being Pushy

Budget conversations are uncomfortable for SDRs. The key is to frame budget as a mutual qualification step, not a sales tactic.

**Framing script:**
> "I want to make sure we're a fit from a budget perspective before we invest more of your time. Our solutions typically range from $X to $Y depending on scope. Does that range align with what you're expecting to invest?"

### Money Discovery Questions

1. "Have you allocated budget for solving this problem?"
2. "What range of investment are you considering for a solution like this?"
3. "How does your organization typically budget for new tools or services?"
4. "Have you purchased a similar solution before? What did you invest?"
5. "If the ROI is clear, is budget something that could be created?"
6. "Who owns the budget for this area?"
7. "Is this a capital expense or an operating expense for you?"

### Money Scoring

| Signal | Score | Interpretation |
|--------|-------|---------------|
| Budget allocated, within our range | Strong | No budget blocker |
| Budget exists but needs reallocation | Moderate | Possible but adds friction |
| No budget, but authority to create it | Moderate | Depends on need and urgency strength |
| No budget, no authority to create it | Weak | Likely stalls at procurement |
| Price objection (too expensive) | Evaluate | May indicate poor fit or need for ROI justification |

## Qualification Call Script Template

### Opening (2 minutes)

> "Thanks for taking the time, [Name]. I appreciate it. Before we dive in, let me set the agenda: I want to learn about what you are working on, understand your challenges, and see if there is a good fit. If there is, I will connect you with a specialist on our team. If not, no hard feelings. Sound good?"

### Discovery and ANUM (12-15 minutes)

**Need (start here to build rapport):**

> "Tell me about how your team currently handles [area]. What is working well, and where are the biggest pain points?"

Follow up: "What is the impact of that? What happens when it goes wrong?"

**Authority:**

> "If you were to bring in a new solution, walk me through how that decision would work at [Company]. Who else would be involved?"

**Urgency:**

> "Is there a timeline for solving this? Anything driving the need to act soon?"

**Money:**

> "I want to respect your time, so let me ask: our solutions typically fall in the range of $X to $Y. Does that align with what you are expecting to invest?"

### Wrap-Up (3 minutes)

If qualified:
> "Based on what you have shared, I think there is a strong fit. I would like to connect you with [AE Name], who specializes in helping companies like yours with [specific area]. Would [day/time] work for a 30-minute conversation?"

If not qualified:
> "I appreciate you sharing this. Based on what I am hearing, it sounds like the timing may not be right / we may not be the best fit right now. Would it be okay if I checked back in [timeframe]?"

## Discovery Question Bank (30 Questions)

| # | Category | Question |
|---|----------|----------|
| 1 | Context | What does your company do, and who are your primary customers? |
| 2 | Context | How large is your team today, and how fast are you growing? |
| 3 | Context | What are your top priorities for this quarter? |
| 4 | Context | What is your biggest strategic initiative this year? |
| 5 | Context | How is your organization structured around [relevant function]? |
| 6 | Pain | What is the biggest challenge your team faces in [area]? |
| 7 | Pain | How are you solving this problem today? |
| 8 | Pain | What tools or processes are you currently using? |
| 9 | Pain | What do you wish your current solution did better? |
| 10 | Pain | How much time does your team spend on [manual task] per week? |
| 11 | Pain | What happens when things go wrong in [process]? |
| 12 | Pain | What does this problem cost you in revenue, time, or headcount? |
| 13 | Pain | How does this affect your ability to hit your goals? |
| 14 | Decision | Have you evaluated solutions like this before? What happened? |
| 15 | Decision | Who else on your team cares about solving this? |
| 16 | Decision | What criteria will you use to evaluate solutions? |
| 17 | Decision | What would need to be true for you to move forward? |
| 18 | Timeline | Where does this fall on your priority list? |
| 19 | Timeline | Is there a specific event or deadline driving this? |
| 20 | Timeline | What would happen if you did nothing for 6 months? |
| 21 | Timeline | Are you actively evaluating other solutions right now? |
| 22 | Budget | What kind of investment range are you considering? |
| 23 | Budget | How do you typically calculate ROI for purchases like this? |
| 24 | Budget | What would success look like in measurable terms? |
| 25 | Budget | What is the cost of the current problem in dollars or time? |
| 26 | Competitive | Are you looking at other vendors? |
| 27 | Competitive | What do you like about what you have seen so far? |
| 28 | Competitive | What is missing from what you have seen? |
| 29 | Competitive | How will you decide between options? |
| 30 | Competitive | What would make you choose us over alternatives? |

## Qualification Scoring: Strong vs. Weak

### Scoring Matrix

| Criteria | Strong (3 pts) | Moderate (2 pts) | Weak (1 pt) | Missing (0 pts) |
|----------|----------------|-------------------|-------------|-----------------|
| **Authority** | Decision maker or strong champion | Influencer with access to decision maker | No access to authority | Unknown |
| **Need** | Active pain with measurable impact | Acknowledged problem, no urgency | "Nice to have" | No need identified |
| **Urgency** | Compelling event within 90 days | Priority this quarter | "Someday" | No timeline |
| **Money** | Budget allocated, in range | Budget available but needs approval | No budget, may create | No budget possible |

### Total Score Interpretation

| Score | Rating | Action |
|-------|--------|--------|
| 10-12 | A-grade opportunity | Pass to AE immediately, flag as high priority |
| 7-9 | B-grade opportunity | Pass to AE with notes, standard priority |
| 4-6 | C-grade opportunity | Nurture, revisit in 30-60 days |
| 0-3 | Not qualified | Disqualify, add to long-term nurture or remove |

## When to Disqualify (and How to Do It Gracefully)

### Disqualification Criteria

Disqualify when:

- [ ] No identifiable need (they do not have the problem you solve)
- [ ] No authority and no path to authority (nobody will champion this)
- [ ] No urgency and no compelling event (this will never become a priority)
- [ ] Budget is fundamentally mismatched (they cannot afford it, period)
- [ ] ICP mismatch (wrong company size, industry, or use case)
- [ ] Competitive lock-in (long-term contract with a competitor, not ending soon)

### Graceful Disqualification Scripts

**No need:**
> "Based on our conversation, it sounds like [area] is in a good place for you right now. That is great. If things change in the future, I would love to reconnect. Mind if I check in in 6 months?"

**Bad timing:**
> "It sounds like the timing is not quite right. I totally understand. I will set a reminder to reach out in [quarter] when this becomes more relevant. Is that okay?"

**Budget mismatch:**
> "I want to be transparent: our solution typically starts at $X, and it sounds like that may be above where you are right now. Rather than waste your time, would it make sense to revisit this when budget opens up?"

## ANUM vs. BANT vs. MEDDIC

| Aspect | ANUM | BANT | MEDDIC |
|--------|------|------|--------|
| **Origin** | Predictable Revenue | IBM (1960s) | PTC (1990s) |
| **Best for** | SDR qualification (initial) | Simple, transactional sales | Complex enterprise sales |
| **Lead with** | Authority | Budget | Metrics |
| **Budget focus** | Last (need drives budget) | First (budget gates everything) | Implicit (Economic Buyer) |
| **Complexity** | Low (4 criteria) | Low (4 criteria) | High (6 criteria) |
| **Deal stage** | Early (prospecting) | Early-Mid | Mid-Late (AE-led) |

**BANT** (Budget, Authority, Need, Timeline): Simple and widely understood, but leading with budget disqualifies too early and misses champion dynamics. Best for transactional sales with short cycles.

**MEDDIC** (Metrics, Economic Buyer, Decision Criteria, Decision Process, Identify Pain, Champion): Comprehensive for complex enterprise deals, but too heavy for SDR-level qualification. Best for AE-managed opportunities with long cycles and buying committees.

**Best practice:** Use ANUM for SDR qualification, then transition to MEDDIC once the AE takes over the opportunity.


<!-- ============================================================ -->
<!-- FILE: references/roles.md -->

# Sales Role Specialization

The single most important principle in Predictable Revenue is separating prospecting from closing. This guide provides complete role definitions, hiring profiles, interview questions, compensation structures, and team sizing guidance for every role in the specialized sales organization.

## Why Specialization Works

When AEs prospect AND close, two things happen:

1. **Pipeline is feast-or-famine.** AEs prospect when pipeline is thin, then stop prospecting to close deals, then pipeline dries up again.
2. **Neither prospecting nor closing gets full attention.** Prospecting requires persistence and volume; closing requires strategic thinking and relationship building. These are different skills and mindsets.

Specialization fixes both problems by giving each function to a dedicated role.

## SDR (Sales Development Rep)

### Role Definition

**Mission:** Generate qualified pipeline through outbound prospecting using Cold Calling 2.0.

**Reports to:** SDR Manager or VP of Sales Development

**Key relationships:** Works closely with AEs (handoff), Marketing (ICP and messaging alignment), Revenue Operations (data and tools).

### Daily Activities

| Time Block | Activity | Duration |
|------------|----------|----------|
| 8:00 - 8:30 | Review responses, prioritize follow-ups | 30 min |
| 8:30 - 10:00 | Send new outbound emails (Cold Calling 2.0) | 90 min |
| 10:00 - 11:00 | Follow-up calls to warm responses | 60 min |
| 11:00 - 12:00 | Research target accounts, build lists | 60 min |
| 12:00 - 1:00 | Lunch | 60 min |
| 1:00 - 2:00 | Qualification calls with interested prospects | 60 min |
| 2:00 - 3:00 | Send follow-up sequences (Day 3, 7, 14) | 60 min |
| 3:00 - 3:30 | Update CRM, log activities | 30 min |
| 3:30 - 4:00 | Prepare handoff notes for AEs | 30 min |
| 4:00 - 5:00 | Training, role-play, team sync | 60 min |

### Skills Needed

| Skill | Why It Matters |
|-------|---------------|
| **Writing** | Cold Calling 2.0 lives and dies by email quality |
| **Research** | Must quickly understand target accounts and find the right contacts |
| **Resilience** | 85-90% of outreach gets no response — thick skin is essential |
| **Organization** | Managing hundreds of accounts across different sequence stages |
| **Curiosity** | Asking great discovery questions during qualification calls |
| **Coachability** | Must rapidly absorb feedback and iterate on approach |

### SDR Metrics

| Metric | Target | Cadence |
|--------|--------|---------|
| Emails sent per day | 50-100 | Daily |
| Response rate | 9-15% | Weekly |
| Qualified meetings booked per week | 3-5 | Weekly |
| Qualified opportunities per month | 10-20 | Monthly |
| Pipeline value generated per month | Company-specific | Monthly |

## MDR (Market Development Rep)

### Role Definition

**Mission:** Qualify inbound leads and route them to the right AE as quickly as possible.

**Reports to:** SDR Manager or Marketing Operations

**Key distinction from SDR:** MDRs work inbound leads that marketing generates. SDRs do outbound prospecting. Mixing these roles kills productivity in both directions.

### Daily Activities

| Time Block | Activity | Duration |
|------------|----------|----------|
| 8:00 - 9:00 | Review overnight inbound leads, prioritize by score | 60 min |
| 9:00 - 11:00 | Qualification calls with inbound leads | 120 min |
| 11:00 - 12:00 | Follow up on pending leads (no-shows, partial info) | 60 min |
| 12:00 - 1:00 | Lunch | 60 min |
| 1:00 - 2:00 | Route qualified leads to AEs, prepare handoff notes | 60 min |
| 2:00 - 3:30 | Afternoon qualification calls | 90 min |
| 3:30 - 4:00 | Update CRM, lead scoring feedback to marketing | 30 min |
| 4:00 - 5:00 | Nurture leads not yet ready (drip sequences, content) | 60 min |

### MDR Metrics

| Metric | Target | Cadence |
|--------|--------|---------|
| Speed to lead (time from form submit to first contact) | < 5 minutes for hot leads | Daily |
| Inbound leads contacted per day | 30-50 | Daily |
| Qualification rate (% of leads that become SQLs) | 15-30% | Weekly |
| Qualified opportunities passed to AEs per month | 15-30 | Monthly |

## AE (Account Executive)

### Role Definition

**Mission:** Close deals from qualified pipeline generated by SDRs and MDRs.

**Reports to:** VP of Sales or Sales Director

### The AE Sales Process

| Stage | Activity | Key Outcome |
|-------|----------|-------------|
| **Discovery** | Deep-dive into prospect's pain, process, and priorities | Clear understanding of need and fit |
| **Demo / Presentation** | Tailored solution presentation | Prospect sees how you solve their problem |
| **Proposal** | Pricing, scope, timeline | Prospect has a concrete offer |
| **Negotiation** | Handle objections, align terms | Agreement on terms |
| **Close** | Get signature, process deal | Revenue booked |
| **Handoff to CSM** | Introduce customer success, transfer context | Smooth onboarding |

### AE Metrics

| Metric | Target | Cadence |
|--------|--------|---------|
| Win rate | 20-30% | Monthly |
| Average deal size | Company-specific | Monthly |
| Sales cycle length | 30-90 days | Monthly |
| Revenue closed per month | Quota-dependent | Monthly |
| Pipeline coverage | 3-4x quota | Weekly |
| Activity: demos per week | 8-12 | Weekly |

**What makes a great AE:** Consultative selling approach, strong discovery skills, business acumen, deal management discipline, and competitive intelligence.

## CSM (Customer Success Manager)

### Role Definition

**Mission:** Retain customers, drive adoption, and grow accounts through expansion.

**Reports to:** VP of Customer Success

### CSM Activities by Customer Lifecycle Stage

| Stage | Activities | Metrics |
|-------|-----------|---------|
| **Onboarding (0-30 days)** | Implementation, training, first value milestone | Time to first value |
| **Adoption (30-90 days)** | Feature adoption, use case expansion, health checks | Product usage metrics |
| **Growth (90+ days)** | QBRs, expansion opportunities, referral requests | NRR, expansion revenue |
| **Renewal** | Renewal negotiation, ROI review | Renewal rate, churn |

### CSM Metrics

| Metric | Target | Cadence |
|--------|--------|---------|
| Net revenue retention (NRR) | > 110% | Quarterly |
| Gross churn rate | < 5% annually | Monthly |
| Expansion revenue | 20-40% of total revenue | Quarterly |
| NPS / CSAT | NPS > 50, CSAT > 4.5/5 | Quarterly |
| Time to first value | < 30 days | Per customer |

## Career Paths

### SDR Career Progression

```
SDR (6-18 months)
  |
  |--- Senior SDR (6-12 months)
  |       |
  |       |--- Account Executive
  |       |--- SDR Team Lead
  |       |--- SDR Manager
  |
  |--- (Direct promotion if strong performance)
          |
          |--- Account Executive
```

### Typical Timeline

| Role | Duration | Promotion Criteria |
|------|----------|-------------------|
| SDR | 6-18 months | Hit quota 3+ consecutive months, strong ANUM qualification |
| Senior SDR | 6-12 months | Consistently top performer, mentors junior SDRs |
| AE | 2-4 years | Hit quota, manage complex deals |
| Senior AE / Enterprise AE | 2+ years | Larger deals, strategic accounts |
| SDR Manager | 1-2 years after Senior SDR | Leadership skills, can recruit and coach |

## Hiring Profiles

### SDR Hiring Profile

| Attribute | What to Look For | Red Flag |
|-----------|-----------------|----------|
| **Coachability** | Asks for feedback, adjusts quickly | Defensive about criticism |
| **Work ethic** | History of hard work (athletics, jobs, side projects) | Entitled attitude |
| **Writing ability** | Clear, concise communication | Verbose, unfocused writing |
| **Curiosity** | Researched your company, asks good questions | Generic interview, no preparation |
| **Resilience** | Has overcome setbacks, handles pressure | Gives up easily, no examples of adversity |
| **Organization** | Can manage multiple tasks, systematic approach | Scattered, forgets follow-ups |

### AE Hiring Profile

| Attribute | What to Look For | Red Flag |
|-----------|-----------------|----------|
| **Consultative approach** | Asks discovery questions in the interview | Talks at you, pitches immediately |
| **Business acumen** | Understands buyer personas, industry dynamics | Cannot articulate how your product creates value |
| **Deal management** | Can walk through a complex deal they managed | Relies on "gut feel" with no process |
| **Competitive awareness** | Knows the landscape, can position | Has not researched competitors |
| **Track record** | Consistent quota attainment (not one lucky year) | Blames territory or market for misses |

## Interview Questions by Role

### SDR Interview Questions

1. "Write me a Cold Calling 2.0 email to a VP of Marketing at a 200-person SaaS company." (Tests writing and understanding of the method.)
2. "Tell me about a time you were told no repeatedly. What did you do?" (Tests resilience.)
3. "I just gave you feedback that your emails are too long. Rewrite the email you just wrote, shorter." (Tests coachability in real time.)
4. "Walk me through how you would research a target account before reaching out." (Tests research skills.)
5. "You have 200 accounts to prospect this quarter. How do you prioritize?" (Tests organization.)
6. "What questions would you ask to determine if a prospect is worth passing to an AE?" (Tests qualification instinct.)

### AE Interview Questions

1. "Walk me through the most complex deal you closed. What was the buying committee, and how did you navigate it?" (Tests deal management.)
2. "Role-play: I am a VP who says your product is too expensive. Respond." (Tests objection handling.)
3. "How do you prepare for a discovery call? Walk me through your process." (Tests methodology.)
4. "You have 3x pipeline coverage but your win rate is 15%. What do you do?" (Tests analytical thinking.)
5. "Tell me about a deal you lost. What happened, and what would you do differently?" (Tests self-awareness.)

## Compensation Benchmarks

### SDR Compensation

| Level | Base Salary | Variable (OTE) | Total OTE | Split |
|-------|------------|-----------------|-----------|-------|
| SDR (entry) | $45K-$55K | $20K-$30K | $65K-$85K | 65/35 |
| SDR (experienced) | $55K-$65K | $25K-$35K | $80K-$100K | 65/35 |
| Senior SDR | $60K-$75K | $30K-$40K | $90K-$115K | 60/40 |
| SDR Manager | $80K-$100K | $30K-$50K | $110K-$150K | 65/35 |

### AE Compensation

| Level | Base Salary | Variable (OTE) | Total OTE | Split |
|-------|------------|-----------------|-----------|-------|
| AE (mid-market) | $70K-$90K | $70K-$90K | $140K-$180K | 50/50 |
| AE (enterprise) | $100K-$130K | $100K-$130K | $200K-$260K | 50/50 |
| Senior AE | $120K-$150K | $120K-$150K | $240K-$300K | 50/50 |

### CSM Compensation

| Level | Base Salary | Variable (OTE) | Total OTE | Split |
|-------|------------|-----------------|-----------|-------|
| CSM | $65K-$85K | $15K-$25K | $80K-$110K | 75/25 |
| Senior CSM | $85K-$110K | $20K-$35K | $105K-$145K | 75/25 |
| CSM Manager | $100K-$130K | $25K-$45K | $125K-$175K | 75/25 |

Note: These are US-based benchmarks. Adjust for geography, company stage, and market conditions.

## Team Sizing: SDR-to-AE Ratios

### General Guidelines

| Deal Size | Recommended SDR:AE Ratio | Rationale |
|-----------|--------------------------|-----------|
| < $10K ACV | 3:1 | High volume, AEs need lots of pipeline |
| $10K-$50K ACV | 2:1 | Balanced volume and deal complexity |
| $50K-$200K ACV | 1:1 or 2:1 | Larger deals need more AE attention |
| > $200K ACV | 1:1 | Strategic selling, fewer but larger deals |

### When to Hire Your Next SDR

Hire another SDR when:

- [ ] Current SDRs consistently hit or exceed quota
- [ ] AEs are closing faster than SDRs can fill pipeline
- [ ] Pipeline coverage drops below 3x for AEs
- [ ] You have a proven, repeatable outbound process
- [ ] Your pipeline math shows a capacity gap

### When to Hire Your Next AE

Hire another AE when:

- [ ] Existing AEs have more than 4x pipeline coverage
- [ ] AEs are declining qualified meetings due to capacity
- [ ] Win rates are dropping because AEs are spread too thin
- [ ] You are expanding into a new market segment or geography

### Team Growth Sequence

For most B2B SaaS companies building from scratch:

| Hire Order | Role | Why |
|-----------|------|-----|
| 1 | First SDR | Prove outbound works before scaling |
| 2 | First AE (or founder closes) | Someone must close what the SDR generates |
| 3 | Second SDR | Double outbound capacity |
| 4 | First MDR | Qualify growing inbound volume |
| 5 | Second AE | Pipeline exceeds one AE's capacity |
| 6 | SDR Manager | 3+ SDRs need a dedicated manager |
| 7 | First CSM | Post-sale attention drives retention and seeds |
| 8 | Scale all roles | Based on pipeline math and conversion data |

This sequence assumes founder-led sales initially, with the first SDR hire being the first step toward a specialized sales organization.


<!-- ============================================================ -->
<!-- FILE: references/team-building.md -->

# Building a Sales Development Team from Scratch

Building a sales development team is one of the highest-leverage investments a B2B company can make. Done right, it creates a predictable pipeline engine. Done wrong, it burns cash and demoralizes talent. This guide covers every step: hiring, onboarding, training, ramping, compensation, management, culture, and scaling.

## Hiring SDRs

### The Ideal SDR Profile

The best SDRs are not necessarily experienced salespeople. They are coachable, resilient, organized, and hungry to learn. Experience matters less than traits.

| Trait | Why It Matters | How to Assess |
|-------|---------------|---------------|
| **Coachability** | SDRs must rapidly absorb feedback and change behavior | Give real-time feedback in the interview, see if they adjust |
| **Resilience** | 85-90% of outreach is ignored or rejected | Ask about adversity: "Tell me about a time you failed repeatedly and kept going" |
| **Writing skill** | Cold Calling 2.0 is email-first; writing quality drives response rate | Ask them to write a sample email live in the interview |
| **Curiosity** | Great SDRs ask great questions during qualification | Note the questions they ask you during the interview |
| **Organization** | Managing hundreds of accounts across sequences requires discipline | Ask how they organize their day, tasks, and follow-ups |
| **Competitiveness** | Internal drive to hit and exceed targets | Look for competitive history: sports, debate, academic achievements |

### Where to Find SDR Candidates

| Source | Quality | Volume | Cost |
|--------|---------|--------|------|
| University recruiting | High (raw talent, coachable) | High | Low |
| Employee referrals | High (pre-vetted) | Low | Low-Medium |
| LinkedIn job postings | Medium | High | Medium |
| SDR-specific job boards (Bravado, RepVue) | Medium-High | Medium | Medium |
| Career changers (teachers, retail, hospitality) | High (customer-facing skills) | Medium | Low |
| Internal transfers (support, success) | High (product knowledge) | Low | Low |
| Recruiting agencies | Variable | High | High |

### Interview Process

| Stage | Duration | Purpose | Interviewer |
|-------|----------|---------|-------------|
| **Phone screen** | 20 min | Culture fit, motivation, basic qualification | Recruiter or SDR Manager |
| **Writing exercise** | 30 min (async) | Write a Cold Calling 2.0 email to a provided target | SDR Manager |
| **Live interview** | 45 min | Deep dive on traits, role-play, real-time coaching | SDR Manager + Senior SDR |
| **Final interview** | 30 min | Team fit, career goals, compensation alignment | VP Sales or Sales Director |
| **Reference check** | 15 min | Verify coachability and work ethic | Recruiter |

### Interview Red Flags

- Cannot articulate why they want this specific role
- Defensive when given feedback during the interview
- Writing sample is verbose, generic, or full of errors
- No questions about the team, culture, or career path
- Talks about wanting to "skip" SDR and go straight to AE
- Cannot provide a specific example of handling rejection

## Onboarding Program: Week-by-Week

### Week 1: Foundation

| Day | Focus | Activities |
|-----|-------|-----------|
| Monday | Company and culture | Company history, mission, values, org chart, team introductions |
| Tuesday | Product deep dive | Product demo, key use cases, competitive landscape |
| Wednesday | Customer deep dive | ICP definition, buyer personas, customer stories |
| Thursday | Tools and systems | CRM setup, email sequencing tool, LinkedIn Sales Navigator |
| Friday | Cold Calling 2.0 intro | Methodology overview, email templates, response handling |

**Week 1 deliverable:** SDR can explain the product, ICP, and Cold Calling 2.0 methodology to a peer.

### Week 2: Skills Building

| Day | Focus | Activities |
|-----|-------|-----------|
| Monday | Email writing workshop | Write 10 personalized emails to real target accounts |
| Tuesday | Research and list building | Build first account list of 50 targets using tools |
| Wednesday | Qualification (ANUM) | Practice qualification framework, role-play discovery calls |
| Thursday | Objection handling | Common objections, response frameworks, role-play |
| Friday | Shadow experienced SDRs | Listen to calls, read email exchanges, ask questions |

**Week 2 deliverable:** SDR has written and received feedback on 10+ emails and can run a qualification call script.

### Week 3: Guided Practice

| Day | Focus | Activities |
|-----|-------|-----------|
| Mon-Tue | Send first emails | First 25-50 outbound emails with manager review before sending |
| Wed-Thu | Handle responses | Manager shadows response handling, provides coaching |
| Friday | First week review | Review metrics, email quality, qualification calls, set goals |

**Week 3 deliverable:** SDR has sent 50+ emails and handled at least 3-5 responses with coaching support.

### Week 4: Increasing Independence

| Day | Focus | Activities |
|-----|-------|-----------|
| Mon-Fri | Full daily workflow | SDR runs the full daily schedule independently |
| Daily | Manager check-in | 15-minute daily debrief on wins, challenges, coaching points |
| Friday | Month 1 review | Formal review of progress, areas for improvement, ramp targets |

**Week 4 deliverable:** SDR is operating independently with daily check-ins. Volume is at 60-70% of full capacity.

## Training Program

### Core Training Modules

| Module | Duration | Frequency | Format |
|--------|----------|-----------|--------|
| Product knowledge | 2 hours | Quarterly refresher | Presentation + quiz |
| ICP and persona updates | 1 hour | Monthly | Discussion with marketing |
| Email writing workshop | 1 hour | Bi-weekly | Peer review, manager feedback |
| Call coaching | 30 min | Weekly | Listen to recorded calls, group feedback |
| Objection handling | 1 hour | Monthly | Role-play scenarios |
| Competitive intelligence | 1 hour | Monthly | Competitive teardown sessions |
| Tool proficiency | 30 min | As needed | CRM, sequencing, LinkedIn tips |

### Role-Playing Program

Role-plays are the single most effective training tool for SDRs. Run them regularly.

**Role-play scenarios to practice:**

1. Cold call to a referred contact (SDR calls after email referral)
2. Qualification call with a skeptical prospect
3. Handling "We already use [Competitor]"
4. Handling "Send me information" (polite brush-off)
5. Handling "I don't have budget right now"
6. Navigating a gatekeeper to reach the referred contact
7. Discovery call with a prospect who gives short answers

## Ramp Expectations

### Ramp Timeline

| Phase | Timeline | Quota Expectation | Manager Involvement |
|-------|----------|-------------------|---------------------|
| **Training** | Weeks 1-2 | No quota | Very high (daily training) |
| **Guided practice** | Weeks 3-4 | No quota | High (daily review) |
| **Early ramp** | Month 2 | 25-40% of full quota | Medium (3x/week check-in) |
| **Mid ramp** | Month 3 | 50-75% of full quota | Standard (weekly 1:1) |
| **Full productivity** | Month 4+ | 100% of full quota | Standard (weekly 1:1) |

### Ramp Warning Signs

| Warning Sign | At Week | Action |
|-------------|---------|--------|
| Cannot write a clean email | 2 | Extra writing coaching, consider fit |
| Zero responses after 200+ emails | 4 | Review email quality, ICP targeting, and deliverability |
| Cannot run a qualification call | 4 | More role-play, shadow senior SDRs |
| Below 25% quota at Month 2 | 8 | Intensive coaching, consider performance plan |
| Below 50% quota at Month 3 | 12 | Performance plan, evaluate fit for the role |

## Compensation Design

### Structure

SDR compensation should have a meaningful variable component tied to outcomes, not just activity.

| Component | Percentage of OTE | Tied To |
|-----------|-------------------|---------|
| Base salary | 60-70% | Showing up and doing the work |
| Variable / commission | 30-40% | Results (qualified opportunities) |

### Variable Compensation Triggers

| Trigger | Amount | Example |
|---------|--------|---------|
| Per qualified opportunity | Fixed bonus | $100-$300 per qualified opp |
| Monthly quota attainment | Multiplier | 1x at quota, 1.5x at 120%, 2x at 150% |
| Opportunity that closes | Downstream bonus | $200-$500 per closed deal sourced |
| Quarterly kicker | Bonus | Extra $1K-$3K for hitting quota all 3 months |

### Compensation Anti-Patterns

| Anti-Pattern | Why It Fails |
|-------------|-------------|
| 100% base, no variable | No incentive to perform above minimum |
| Variable tied to emails sent | Rewards activity, not results |
| Variable tied only to closed deals | SDR cannot control AE's close rate; too delayed |
| Uncapped but unrealistic quotas | Feels like a bait-and-switch |
| Low base with high variable | SDRs feel financially insecure, high turnover |

## Performance Management

### Weekly 1:1 Structure

Every SDR should have a weekly 1:1 with their manager. Keep it consistent and structured.

| Agenda Item | Duration | Purpose |
|-------------|----------|---------|
| Wins and highlights | 5 min | Celebrate progress, build confidence |
| Metrics review | 10 min | Review weekly activity and outcomes vs. targets |
| Pipeline review | 10 min | Walk through active prospects, discuss strategy |
| Coaching moment | 10 min | One specific skill to work on this week |
| Blockers and support needed | 5 min | Remove obstacles, provide resources |

### Monthly Performance Review

| Category | Metrics | Weight |
|----------|---------|--------|
| Results | Qualified opportunities generated | 50% |
| Activity | Emails sent, calls made, responses handled | 20% |
| Quality | Email quality score (peer/manager review), qualification accuracy | 20% |
| Development | Coachability, improvement trajectory, initiative | 10% |

## SDR Motivation and Culture

### What Motivates SDRs

| Motivator | How to Provide It |
|-----------|-------------------|
| **Career growth** | Clear SDR-to-AE or SDR-to-Manager path with defined criteria |
| **Competition** | Leaderboards, monthly contests, team challenges |
| **Recognition** | Public shout-outs for big wins, weekly highlights |
| **Learning** | Ongoing training, lunch-and-learns, conference budget |
| **Autonomy** | Let top performers experiment with messaging and strategy |
| **Money** | Achievable variable comp that rewards excellence |
| **Team belonging** | Team events, SDR Slack channel, shared wins |

### Culture Killers

- Unrealistic quotas that nobody hits
- Micromanaging activity (counting emails instead of coaching quality)
- No career path visibility
- Tolerating poor performers (drags down the whole team)
- Blaming SDRs for pipeline misses when the real issue is ICP or messaging

## Scaling the Team

### When to Scale

Scale your SDR team when you have validated these conditions:

- [ ] First SDR(s) consistently hitting quota for 2+ months
- [ ] Conversion rates are stable and documented
- [ ] Pipeline math model is calibrated with real data
- [ ] Onboarding and training program is documented
- [ ] CRM and sequencing tools can handle more volume
- [ ] AE capacity exists to close the additional pipeline

### How to Scale

| Phase | Team Size | Focus |
|-------|-----------|-------|
| **Prove** | 1-2 SDRs | Validate outbound works for your ICP and deal size |
| **Build** | 3-5 SDRs | Hire SDR Manager, formalize process and training |
| **Scale** | 6-12 SDRs | Add team leads, segment by market or territory |
| **Optimize** | 12+ SDRs | Dedicated enablement, specialized SDR segments, career paths |

### Hiring Cadence

- Hire in cohorts of 2-3 (shared onboarding, built-in peer support)
- Space cohorts 4-6 weeks apart (manager capacity to onboard)
- Never hire more SDRs than your manager can effectively coach (6-8 per manager max)

## The SDR Manager Role

### When to Hire

Hire a dedicated SDR Manager when you have 3 or more SDRs. Before that, the VP of Sales or founder can manage SDRs directly.

### SDR Manager Responsibilities

| Category | Activities |
|----------|-----------|
| **Hiring** | Source candidates, run interviews, make offers |
| **Onboarding** | Execute week-by-week onboarding for every new hire |
| **Coaching** | Weekly 1:1s, call reviews, email reviews, role-plays |
| **Performance** | Track metrics, run performance reviews, manage PIPs |
| **Process** | Own and improve outbound playbook, sequences, templates |
| **Reporting** | Weekly pipeline report to VP Sales, monthly team performance |
| **Culture** | Contests, recognition, team events, motivation |
| **Cross-functional** | Align with Marketing on ICP, with AEs on handoff quality |

### SDR Manager Profile

| Trait | Why |
|-------|-----|
| Former top SDR or AE | Understands the role from experience |
| Coaching orientation | Gets energy from developing people, not just hitting numbers |
| Data-driven | Manages by metrics, not gut feel |
| Organized | Can manage hiring, onboarding, and coaching simultaneously |
| High energy | SDR teams feed off their manager's energy |
| Patient | Ramp takes time; new hires need support, not pressure |
