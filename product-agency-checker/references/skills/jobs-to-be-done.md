<!-- النص الكامل لمهارة jobs-to-be-done من wondelai/skills عبر w-skills (436074a)، دون تعديل: SKILL.md أولًا، ثم ملفات references/ بترتيبها (5). الروابط النسبية مثل references/x.md تعني القسم «FILE: references/x.md» في هذا الملف. -->

---
name: jobs-to-be-done
description: 'Discover what customers truly need by analyzing the "job" they hire your product to do. Use when the user mentions "customer discovery", "why customers churn", "what job does this solve", "competing against luck", "product-market fit", "switching behavior", "milkshake moment", or "functional vs emotional jobs". Also trigger when investigating why users choose competitors, designing features around real customer needs, or reframing a value proposition. Covers JTBD interviews, competition analysis, and jobs-oriented roadmaps. For product positioning, see obviously-awesome. For rapid validation, see design-sprint. For non-leading interview technique, see mom-test.'
license: MIT
metadata:
  author: wondelai
  version: "1.5.0"
---

# Jobs to Be Done Framework

Framework for discovering innovation based on a fundamental truth: customers don't buy products -- they "hire" them to do a specific job in their lives.

## Core Principle

**Job to Be Done** = the progress a customer wants to make in specific circumstances.

Key elements of the definition:
- **Progress** (not goal, not solution) -- the customer wants to move from the current state to a better one
- **Circumstances** -- context determines the job, not customer attributes (demographics are useless)
- **Hiring/Firing** -- the customer actively chooses a product for the "job"

## Scoring

**Goal: 10/10.** Score 1 point per satisfied row in the Quick Diagnostic (7 rows) plus up to 3 points for depth: +1 if all three job dimensions are evidenced, +1 if the job statement avoids any product/solution name, +1 if competition includes non-consumption. Bands: **9-10** = job stated without the product, all four forces mapped, three dimensions evidenced, non-obvious competition and Little Hire tracked; **5-6** = job named but one or two diagnostic rows fail (usually missing forces or emotional/social dimensions); **<=3** = product-first framing, demographic segmentation, or Pull-only thinking. Always state the current score and the specific diagnostic rows to fix.

## Three Dimensions of Every Job

Every job has three inseparable dimensions -- omitting any means failure:

| Dimension | Question | Example (milkshake) |
|-----------|----------|---------------------|
| **Functional** | What does the customer need to do? | Occupy myself during a boring commute |
| **Emotional** | How do they want to feel? | Have a small treat for myself |
| **Social** | How do they want to be perceived? | As a sensible parent (not buying donuts) |

## Framework

### 1. The Job Statement

**Core concept:** A job statement captures the progress a customer seeks in a specific circumstance, in a structured format separating context, desired progress, and expected outcome.

**Why it works:** Because jobs are stable while solutions churn, anchoring on the job protects a roadmap from chasing features that the next technology shift makes irrelevant.

**Key insights:**
- Format: "When [circumstances], I want to [progress], so I can [outcome]"
- Circumstances matter more than demographics -- the same person has different jobs in different situations
- A well-written job statement never mentions your product or any specific solution
- Jobs are stable over time; solutions change but the underlying job persists

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| New product ideation | Define the job before brainstorming features | "When I'm commuting alone, I want something to occupy me and satisfy hunger, so I'm not hungry until lunch" |
| Feature prioritization | Evaluate whether a feature serves the core job | Features that advance the stated job beat nice-to-haves |
| Positioning & messaging | Use job statement language in copy | Lead with circumstance and progress, not product specs |

**Copy patterns:**
- "When you're [circumstance], you need [progress] -- that's exactly what [product] does"
- Lead with the situation the customer recognizes, not the product category
- Mirror the emotional and social dimensions alongside the functional one

See [references/innovation-process.md](references/innovation-process.md) when running an innovation project end-to-end -- the job-hunting methodology, the job atlas, and fill-in statement templates.

### 2. Forces of Progress (Push, Pull, Anxiety, Habit)

**Core concept:** The decision to "hire" a new product results from four forces: Push (frustration with the current situation), Pull (attraction of the new solution), Anxiety (fear of the new), and Habit (comfort with the current behavior). Change happens only when Push + Pull > Habit + Anxiety.

**Why it works:** Most innovation efforts only increase Pull while ignoring the anti-change forces -- which is why great products still fail to gain adoption.

**Key insights:**
- Push: "this annoys me"; Pull: "I want this"; Habit: "I've always done it this way"; Anxiety: "what if it doesn't work?"
- Reducing anxiety and habit is often more effective than increasing push and pull
- Passive seekers (vaguely aware of a problem) are easier to influence than active seekers who already have criteria

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| Onboarding design | Reduce anxiety with trials, guarantees, social proof | Money-back guarantee answers "what if it doesn't work?" |
| Switching campaigns | Make migration effortless to defeat habit | One-click data import from competitor |
| Content marketing | Awaken push in passive seekers by naming the frustration | "5 signs your current tool is costing you hours every week" |

**Copy patterns:**
- Address anxiety directly: "No lock-in, cancel anytime, your data is always yours"
- Name the push: "Tired of [frustration]? There's a better way"
- Reduce habit friction: "Switch in 5 minutes -- we import everything automatically"

See [references/competitive-strategy.md](references/competitive-strategy.md) when mapping competitors or writing positioning -- forces analysis, the non-obvious-competition tables, and the jobs-based positioning formula with worked examples.

### 3. The Big Hire & Little Hire

**Core concept:** Two distinct decision moments: the Big Hire (purchase/signup, happens once) and the Little Hire (decision to use in the moment, happens repeatedly). Winning the Big Hire does not guarantee the Little Hire.

**Why it works:** Many products win the sale but lose the customer because they optimize only the purchase decision -- understanding both moments reveals where retention problems truly originate.

**Key insights:**
- Big Hire is driven by marketing, onboarding, and first impressions; Little Hire by product quality, UX, and ongoing value
- Big Hire anxiety is purchase risk; Little Hire anxiety is effort and learning curves
- Retention problems are almost always Little Hire failures -- purchased but never used

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| Retention analysis | Separate Big Hire from Little Hire metrics | Track "first use after signup" and "weekly active usage" apart from signup conversion |
| Product design | Optimize repeated usage, not just first impressions | Reduce daily-workflow friction even when onboarding is smooth |
| Customer success | Monitor Little Hire signals to predict churn | Declining usage frequency signals upcoming churn |

**Copy patterns:**
- Big Hire copy sells the promise: "Transform how you [job]"
- Little Hire copy sells ease: "One click and you're done"
- Re-engagement copy addresses the failure: "We've made [specific friction] easier"

See [references/case-studies.md](references/case-studies.md) when you need a worked precedent to reason from -- full Big Hire / Little Hire breakdowns of SNHU, American Girl, and Intuit.

### 4. Competitive Landscape (Non-Obvious Competition)

**Core concept:** True competition is everything a customer can "hire" for the same job, often from completely different categories. Competitors are defined by the job, not by industry classification.

**Why it works:** Category-based analysis creates blind spots: a milkshake competes with bananas, bagels, and podcasts; Netflix competes with TikTok, sleep, and family conversation. Mapping the full landscape around the job reveals threats and opportunities traditional analysis misses.

**Key insights:**
- Non-consumption (doing nothing) is often the biggest competitor
- Workarounds and compensating behaviors reveal unserved jobs -- people hack, combine, and improvise
- Integrate where performance is "not good enough" for the job; modularize where it's "good enough"
- The best positioning answers "what job are we the best hire for?", not "how do we compare to similar products?"

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| Competitive analysis | Map all hires for the same job across categories | A PM tool competes with spreadsheets, sticky notes, email, and memory |
| Positioning strategy | Position against the real alternative | Position against "doing it manually", not a named competitor |
| Pricing strategy | Price against the job's value | If the job saves 10 hours/week, price against that time, not similar SaaS |

**Copy patterns:**
- "Stop using [workaround] for [job] -- there's a purpose-built solution"
- "You wouldn't hire a [bad fit] to [job] -- so why are you using [current hack]?"
- Position around the job outcome, not feature comparison charts

### 5. Customer Discovery Interviews

**Core concept:** Don't ask customers "what do you need" -- they don't know. Instead, reconstruct the purchase timeline (first thought, search, purchase, usage) to uncover the real job.

**Why it works:** Customers rationalize decisions after the fact and can't articulate latent needs; walking backward through concrete events reveals the true circumstances, forces, and tradeoffs that drove behavior.

**Key insights:**
- First thought: "When did you first look for a solution? What was happening in your life? What frustrated you?"
- Search: "What alternatives did you consider? What eliminated options? Who did you talk to?"
- Purchase: "Where were you? What ultimately convinced you? What were you afraid of?"
- Usage: "Is it doing what you expected? What surprised you? What's still missing?"
- Signals of undiscovered jobs: workarounds, non-consumption, compensating behaviors, negative emotions toward current solutions
- Ask only about past events, never hypotheticals ("would you...", "do you wish...") -- a question that names your solution or a benefit leads the subject and produces confirmation, not discovery

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| New market entry | Interview recent switchers | Reconstruct what pushed them away and pulled them in |
| Churn reduction | Interview churned customers on their timeline | Was it Big Hire (wrong expectations) or Little Hire (poor daily experience)? |
| Feature discovery | Interview customers using workarounds | Spreadsheets alongside your product reveal an unmet job dimension |

**Copy patterns:**
- Use exact customer language from interviews in marketing copy
- "We heard you say [verbatim quote] -- so we built [feature]"
- Frame benefits in the circumstances and emotions customers actually described

### 6. Designing for the Job

**Core concept:** Build the entire experience -- features, metrics, organization -- around helping the customer accomplish their job, not around internal capabilities or feature parity.

**Why it works:** When every decision answers "will this help the customer better accomplish their job?", teams avoid feature bloat and build coherent products; if you can't answer it, you don't understand the job yet.

**Key insights:**
- Replace customer satisfaction metrics with "did the job get done?"
- Replace NPS with "reasons for hiring and firing"; replace feature usage with "progress on the job"
- Organize teams and processes around jobs, not internal capabilities or product components

**Product applications:**

| Context | Application | Example |
|---------|-------------|---------|
| Metrics design | Measure job completion | "Time from problem to resolution", not "features used per session" |
| Product roadmap | Prioritize across job dimensions | A functional fix that ignores the emotional dimension may not move the needle |
| Organizational alignment | Structure teams around jobs | A "morning commute job" team owns content, packaging, and distribution |

**Copy patterns:**
- "Built for [the job], not for [the category]"
- "Everything you need to [job] -- nothing you don't"
- Emphasize outcome and progress, not features and specifications

See [references/organizational-change.md](references/organizational-change.md) when adoption is the bottleneck rather than the analysis -- escaping the feature-factory trap, winning executive buy-in, and managing the change.

## Common Mistakes

| Mistake | Why It Fails | Fix |
|---------|-------------|-----|
| Defining jobs narrowly around your product | Misses the real competitive landscape | Define the job from the customer's perspective, never mentioning your product |
| Ignoring emotional and social dimensions | Functional-only jobs miss why customers choose and stay | Always complete all three dimensions |
| Confusing jobs with goals or tasks | Goals too abstract ("be healthy"), tasks too specific ("click button") | Jobs = progress in specific circumstances |
| Only increasing Pull | Great products fail when switching costs and fear stay high | Map all four forces; design interventions for Anxiety and Habit |
| Winning the Big Hire, ignoring the Little Hire | High acquisition, high churn -- purchased but never used | Track and optimize repeated usage separately from purchase |
| Asking customers "what do you want?" | Rationalization and incremental feature requests | Use timeline-based interviews reconstructing actual behavior |
| Defining competition by category | Blind spots from adjacent categories and non-consumption | Map every alternative hire for the job, including doing nothing |

## Quick Diagnostic

| Question | If No | Action |
|----------|-------|--------|
| Can you state the job in one sentence without mentioning your product? | Product-focused, not job-focused | Write: "When [circumstances], I want to [progress], so I can [outcome]" |
| Have you mapped all four forces? | Over-investing in Pull, ignoring barriers | Design specific interventions for Anxiety and Habit |
| Do you know the emotional and social dimensions? | May win functionally but lose on experience | Run discovery interviews on feelings and social context |
| Have you identified non-obvious competitors? | Competitive blind spots | List everything hireable for the job, including non-consumption |
| Are you tracking Little Hire separately from Big Hire? | Can't tell acquisition problems from retention problems | Separate purchase-conversion and repeated-usage metrics |
| Can your team explain how each feature serves the job? | Building without strategic grounding | Require proposals to name the job dimension served |
| Have you interviewed customers about their purchase timeline? | Job understanding based on assumptions | Run 10+ interviews reconstructing first-thought-to-usage |

When the inline Quick Diagnostic above is not enough -- you are diagnosing a *symptom* (low signups, high churn, "used wrong") or need JTBD-specific metrics -- see [references/diagnostics.md](references/diagnostics.md): the "why aren't they buying" symptom table, churn-pattern tables, and traditional-vs-JTBD metric swaps.

## Further Reading

For the complete methodology, case studies, and deeper insights:

- [*"Competing Against Luck: The Story of Innovation and Customer Choice"*](https://www.amazon.com/Competing-Against-Luck-Innovation-Customer/dp/0062435612?tag=wondelai00-20) by Clayton M. Christensen, Taddy Hall, Karen Dillon, and David S. Duncan

## About the Author

**Clayton M. Christensen** (1952-2020) was the Kim B. Clark Professor of Business Administration at Harvard Business School, best known for the theory of disruptive innovation introduced in *The Innovator's Dilemma* (1997). He developed Jobs to Be Done as a practical innovation methodology in *Competing Against Luck* (2016) and was repeatedly ranked the world's #1 management thinker by Thinkers50.


<!-- ============================================================ -->
<!-- FILE: references/case-studies.md -->

# JTBD Case Studies

## 1. McDonald's Milkshake

### Situation
McDonald's wanted to increase milkshake sales. Traditional research (focus groups, surveys) gave conflicting results: "less sweet," "more chocolate," "more fruit chunks."

### Job Discovery
Observation revealed that 40% of milkshakes were bought in the morning, by solo drivers, to-go.

**Morning job:** "When I'm driving alone to work and have a boring hour of commute, I want something to keep my hands busy, satisfy my hunger until lunch, and give me a small pleasure."

**Afternoon job (different!):** "When picking up my child from school, I want to be a good parent and give them a small reward, but without feeling guilty."

### Competition Through Job Lens
- Morning job: banana, bagel, coffee, boredom, podcast
- Afternoon job: ice cream, candy, toy, parental attention

### Solution
- **Morning milkshake:** thicker (takes longer to drink), with chunks (more interesting), larger, easier to buy (drive-through kiosk)
- **Afternoon milkshake:** smaller (sense of moderation), faster to drink (child doesn't get bored)

### Lesson
The same product can serve completely different jobs. Improving the "product" without understanding the job leads nowhere.

---

## 2. Southern New Hampshire University (SNHU)

### Situation
SNHU was a small college with 2,500 students. They launched an online program that exploded to 100,000+ students.

### Job Discovery
Typical online student: 30+ years old, working, often with family, interrupted education years ago.

**Job:** "When I realize I'm stuck in my career and need a degree to advance, but I have a job, family, and little time, I want to get a degree without turning my life upside down."

### Job Dimensions
- **Functional:** Get a degree from an accredited institution
- **Emotional:** Feel that I'm growing, prove to myself that I can do it
- **Social:** Show my family I'm setting a good example; not look like a "student" at work

### Competition
- Doing nothing (most common!)
- Other online universities
- Industry certifications
- Changing jobs without a degree

### Breakthrough Changes
1. **Onboarding:** Calling applicants within minutes (not days) - reduces "can I do this" anxiety
2. **Personal advisor:** One point of contact throughout studies - like GPS, not bureaucracy
3. **Credit transfer:** Liberal policy for recognizing previous courses - faster to the goal
4. **Communication:** Simplicity, no academic jargon - "we work for you, not the other way around"

### Lesson
SNHU doesn't compete with Harvard - it competes with "doing nothing." The job isn't "education" but "unfreezing a stuck life."

---

## 3. American Girl

### Situation
Premium doll company ($100+) at a time when competitors offered dolls for $20.

### Job
**Mothers/grandmothers:** "When I want to have a meaningful moment with my daughter/granddaughter and pass on values, I want an experience that connects us and teaches, not just a toy."

**Girls (8-12):** "When I'm at an age where I don't want to be a 'little girl' anymore but I'm not yet a teenager, I want something that takes me seriously and says my interests matter."

### Dimensions
- **Functional:** Playing with doll, reading stories
- **Emotional:** Feeling "grown up," understood
- **Social:** Ritual with mother/grandmother, belonging to American Girl "club"

### Experience Integration
- Doll + book with story (context, values)
- Stores with hair salons for dolls
- Restaurants where girls eat with their dolls
- Magazine, events, community

### Competition
- Not other dolls (!)
- Other "moments with daughter": trips, movies, shopping
- Other ways to pass on values: conversations, books
- Non-consumption: "I'll just buy something at the store"

### Lesson
American Girl sells an experience-ritual, not a doll. That's why $100+ price makes sense - it's not a "toy" but a "moment with daughter."

---

## 4. Intuit QuickBooks

### Situation
QuickBooks dominated among small businesses. Attempts to enter the "even smaller" segment (freelancers, single-person) by simplifying the product didn't work.

### Job Discovery
Freelancers have a different job than small businesses.

**Small business job:** "Manage company finances professionally and in compliance with regulations"

**Freelancer job:** "When I send an invoice to a client, I want to know I'll get paid, and I don't want to feel like an amateur"

### Breakthrough: Mint.com → QuickBooks Self-Employed
Instead of "stripped-down QuickBooks" - a completely new product:
- Automatic expense tracking (not manual bookkeeping)
- Bank account integration
- Simple split: business vs personal
- Real-time tax estimation

### Lesson
"Simpler version of the same thing" isn't innovation. Different job requires different product, not a simplified old one.

---

## 5. Airbnb vs Hotels

### Business traveler job
"When I travel for work, I want efficiency, predictability, and ability to work"
→ Hotel wins (standardization, wifi, desk, room service)

### Family traveler job
"When we go somewhere with kids for a week, we want to feel at home, have space, cook, be together"
→ Airbnb wins (kitchen, rooms, locality, group pricing)

### "Experience" job
"When I want to really get to know a place and feel the locality, not be a tourist"
→ Airbnb wins (local hosts, authentic locations)

### Lesson
Airbnb doesn't compete with "hotels" - it competes for specific jobs. For some jobs, a hotel is a better "employee."

---

## Patterns from Case Studies

### 1. Same product, different jobs
Morning vs afternoon milkshake - require different solutions even though it's "the same product."

### 2. Competition from unexpected places
- SNHU: competitor is "doing nothing"
- American Girl: competitor is "other activities with daughter"
- Milkshake: competitor is banana and boredom

### 3. Integration for poorly understood jobs
American Girl and SNHU heavily integrated the experience because the job was poorly served by existing solutions.

### 4. Emotions and social aspects often more important than functionality
- SNHU: "prove to myself I can do it"
- American Girl: "moment with daughter"
- Milkshake: "small pleasure to start the day"

### 5. Anti-change forces are powerful
SNHU won mainly by reducing anxiety (quick callback, personal advisor) - not by "better education."


<!-- ============================================================ -->
<!-- FILE: references/competitive-strategy.md -->

# JTBD Competitive Strategy

Analyzing competition through the jobs lens and building differentiated positioning.

## Rethinking Competition

### The Traditional View (Wrong)

"Our competitors are companies that sell similar products in our category."

### The JTBD View (Right)

"Our competitors are anything a customer might hire to get their job done."

This fundamental shift reveals:
- Non-obvious competitors you're losing to
- Opportunities in adjacent spaces
- Why customers choose seemingly inferior solutions

---

## Non-Obvious Competition

### Finding Hidden Competitors

Ask: "What else do customers hire for this job?"

| Job | Obvious Competitor | Non-Obvious Competitors |
|-----|-------------------|------------------------|
| Commute entertainment | Other podcasts | Music, audiobooks, silence, phone calls |
| Evening relaxation | Other streaming services | Video games, reading, wine, sleep |
| Learn new skills | Other courses | Books, YouTube, mentors, trial and error |
| Stay informed | Other news apps | Twitter, newsletters, colleagues, podcasts |
| Celebrate achievement | Other restaurants | Home cooking, vacation, gifts, party |

### The Milkshake Discovery

The famous milkshake study revealed:
- **Assumed competitors:** Other fast food beverages, breakfast items
- **Actual competitors:** Bananas, bagels, donuts, boredom itself

The job wasn't "consume breakfast"—it was "make my commute tolerable and keep me full until lunch."

### Mapping Your Competition

**Step 1:** Define the job (not the product category)

**Step 2:** List everything customers currently hire:
- Direct competitors (same category)
- Indirect competitors (different category, same job)
- Non-consumption (doing nothing)
- DIY/workarounds (cobbling solutions together)

**Step 3:** Understand why each gets hired:
- What's the circumstance?
- What dimension does it serve best? (Functional/Emotional/Social)
- What trade-offs do customers accept?

**Example: Project Management Software**

Job: "Keep my team aligned and projects on track so nothing falls through cracks"

| Alternative | Why Hired | Dimension Served |
|-------------|-----------|------------------|
| Asana/Monday | Full visibility, accountability | Functional |
| Spreadsheets | Flexibility, no learning curve | Functional |
| Email threads | Everyone has it, simple | Functional |
| Slack channels | Real-time, casual | Social |
| Regular meetings | Face-to-face accountability | Emotional/Social |
| One person remembers everything | No tool adoption needed | Functional |
| Nothing (hope for the best) | Zero effort | - |

---

## Jobs-Based Positioning

### The Positioning Formula

```
For [customers in these circumstances]
who [have this job to do]
our [product/service]
is the [frame of reference]
that [does the job better because]
unlike [alternative]
we [key differentiator].
```

### Example Positioning Statements

**Traditional (weak):**
"Monday.com is a work operating system that helps teams manage projects and workflows."

**Jobs-based (strong):**
"For growing teams who feel like projects keep slipping through cracks, Monday.com is the work management platform that gives everyone visibility into what's happening without adding overhead, unlike spreadsheets that get outdated or meetings that waste time."

**More examples:**

Slack:
"For remote teams who feel disconnected and out of the loop, Slack is the communication hub that makes you feel like you're in the same room, unlike email that buries important messages or video calls that require scheduling."

Duolingo:
"For busy people who want to learn a language but have always given up, Duolingo is the learning app that fits language practice into small daily moments, unlike courses that require big time commitments or tutors that require scheduling and money."

---

## Competing Against Non-Consumption

### Why Non-Consumption Matters

The biggest competitor is often "doing nothing." People who:
- Haven't realized they have the problem
- Don't think solutions exist
- Think solutions are too expensive/complicated
- Tried before and gave up

### Non-Consumption Opportunities

| Category | Non-Consumer | Why They Don't Consume | Opportunity |
|----------|--------------|----------------------|-------------|
| Financial planning | Young professionals | Think it's for wealthy people | Simplified, low-cost planning |
| Higher education | Working adults | Can't attend campus | Online, flexible degrees |
| Video editing | Small business owners | Too complicated | Simplified, template-based tools |
| Home improvement | Renters, beginners | Feels overwhelming | Step-by-step guidance |
| Mental health | Most adults | Stigma, cost, access | Anonymous, affordable apps |

### Winning Non-Consumers

To convert non-consumers:

1. **Lower the barrier to entry**
   - Reduce price
   - Simplify the experience
   - Remove expertise requirements

2. **Reduce anxiety**
   - Eliminate commitment
   - Provide strong guarantees
   - Show "people like me" success stories

3. **Reframe the job**
   - Make it about a job they already care about
   - Connect to existing behaviors
   - Show quick wins possible

**SNHU Example:**
- Traditional barrier: Campus attendance required
- SNHU reframe: "Get a degree without putting life on hold"
- Job focus: Career advancement, not "being a student"

---

## Price Strategy Through JTBD

### Price Based on Job Value, Not Cost

Traditional pricing: Cost + margin = price
JTBD pricing: Job value to customer = pricing ceiling

**Questions to determine job value:**
- What does getting this job done save/earn the customer?
- What are they currently paying to get it done (including time)?
- How important is this job relative to other spending?
- What's the cost of the job NOT getting done?

### Premium Pricing Justification

Charge more when:
- You serve job dimensions competitors ignore (especially emotional/social)
- You reduce anxiety in high-stakes situations
- You save significant time for time-strapped customers
- You eliminate effort for effort-averse customers

### Price Relative to Alternatives

| Alternative | Price | Job Performance |
|-------------|-------|-----------------|
| Your product | $100/mo | Excellent |
| Direct competitor | $80/mo | Good |
| DIY solution | $0 (but hours/week) | Adequate |
| Doing nothing | $0 | Job not done |

**Frame your price against the cost of alternatives, including their hidden costs (time, frustration, opportunity cost).**

---

## Differentiation Strategy

### Differentiate on the Underserved Dimension

Most competitors fight on functional dimensions. Differentiate on:

**Emotional dimension:**
- How customers feel while using the product
- Confidence, peace of mind, delight
- Reduced anxiety, eliminated frustration

**Social dimension:**
- How customers appear to others
- Status, belonging, identity
- What others think of their choice

### Differentiation Examples

| Product | Functional (table stakes) | Real Differentiation |
|---------|---------------------------|---------------------|
| Mailchimp | Sends emails | Makes small business owners feel like legitimate marketers |
| Slack | Team messaging | Makes teams feel connected and in sync |
| Notion | Documentation | Makes users feel organized and in control |
| Tesla | Electric car | Makes owners feel innovative and responsible |

### The Differentiation Test

Ask current customers:
- "Why did you choose us over [alternative]?"
- "What would you tell a friend about why they should use us?"
- "What would you miss most if you couldn't use us anymore?"

**If answers are only functional, you have a differentiation problem.**

---

## Competitive Response Framework

### When a Competitor Launches a Feature

**Don't automatically copy.** Instead ask:
1. What job does this feature serve?
2. Is that job a priority for OUR customers?
3. Do we serve that job differently/better already?
4. Should we compete or differentiate?

### When Losing Deals to Competitors

Interview lost customers:
1. "What job were you trying to get done?"
2. "What did [competitor] do better for that job?"
3. "Was there anything we did better that wasn't enough?"
4. "What almost made you choose us?"

**Pattern recognition:** If you consistently lose on price, you're not communicating job value. If you consistently lose on features, you might be targeting the wrong customers.

### When Entering an Established Market

Don't compete head-to-head. Instead:
1. Find underserved customer segments (different circumstances)
2. Find underserved job dimensions (emotional/social)
3. Find simpler jobs that incumbents over-serve
4. Find more demanding jobs that incumbents can't serve

---

## Strategic Decision Framework

### Should We Build This Feature?

| Question | If Yes | If No |
|----------|--------|-------|
| Does it help customers do the job better? | Consider building | Don't build |
| Do customers currently struggle with this part of the job? | Higher priority | Lower priority |
| Will competitors match it easily? | Temporary advantage | Sustainable advantage |
| Does it serve our target customer's priority jobs? | Aligned | Misaligned |

### Should We Enter This Market?

| Question | If Yes | If No |
|----------|--------|-------|
| Is there an important job being poorly served? | Opportunity | Crowded market |
| Can we serve it better than alternatives? | Competitive advantage | Why would customers switch? |
| Are the customers we'd serve aligned with our strengths? | Good fit | Resource stretch |
| Is the job stable or growing? | Sustainable | Declining opportunity |

### Should We Worry About This Competitor?

| Question | If Yes | If No |
|----------|--------|-------|
| Are they serving the same job? | Direct threat | Different jobs |
| Are they serving our customers' priority dimensions? | Serious threat | Parallel play |
| Are they better on dimensions that matter? | Urgent response needed | Monitor |
| Can they take our customers? | Defensive action needed | Offensive opportunity |


<!-- ============================================================ -->
<!-- FILE: references/diagnostics.md -->

# Product Diagnostics Through JTBD Lens

## Checklist: Do You Know Your Product's Job?

### Level 1: Basic Understanding

- [ ] You can describe the job in one sentence without using the product name
- [ ] You know the circumstances in which the job arises
- [ ] You know what customer did BEFORE using your product
- [ ] You understand the functional, emotional, AND social dimensions

### Level 2: Deep Understanding

- [ ] You know what you really compete with (not just "direct competitors")
- [ ] You understand push/pull and habit/anxiety forces for your customer
- [ ] You can distinguish Big Hire from Little Hire
- [ ] You know why customers "fire" your product

### Level 3: Organizational Implementation

- [ ] Product decisions are filtered through the job lens
- [ ] Metrics measure job completion, not just usage
- [ ] Roadmap is oriented toward better job execution
- [ ] Team can articulate the customer's job

## Red Flags - Signs You Don't Know the Job

1. **You describe product through features** - "it's a tool for X with Y feature"
2. **Competition is only "similar products"** - you don't see non-obvious competitors
3. **You segment by demographics** - "target is men 25-35"
4. **High acquisition, low retention** - you win Big Hire, lose Little Hire
5. **Customers use product "wrong"** - they create workarounds

## Diagnostic Framework

### Why Aren't Customers Buying?

| Symptom | Probable Cause | Action |
|---------|----------------|--------|
| They don't know we exist | Job is poorly articulated in messaging | Rewrite messaging around the job |
| They know but don't try | Anxiety about new > Pull | Reduce friction, offer guarantees |
| They try but don't buy | Product doesn't do the job | Investigate gap between promise and reality |
| They buy but don't use | Little Hire lost | Redesign the moment of use |
| They use but churn | Job changed or better "employee" appeared | Investigate "firing" reasons |

### "Firing" Interview (Churn Interview)

Questions for customers who left:

1. "What did you do before us? Why did you come to us?"
2. "What changed that made you start looking for alternatives?"
3. "What ultimately convinced you to leave?"
4. "What do you do now instead of us? Does it do the job better?"
5. "If we could change one thing, what would it be?"

### "Hiring" Interview (New Customer Interview)

Questions for new customers (within 2 weeks):

1. "When did you first think about looking for a solution?"
2. "What was the trigger - what was happening then?"
3. "What alternatives did you look for? What disqualified them?"
4. "What ultimately convinced you to choose us?"
5. "What were you afraid of before buying?"
6. "Is the product doing what you expected?"

## JTBD Metrics

### Instead of Traditional Metrics:

| Traditional Metric | Problem | JTBD Metric |
|-------------------|---------|-------------|
| DAU/MAU | Doesn't tell if job is being done | % of completed "jobs" |
| Time in app | More ≠ better | Time to job completion |
| Feature adoption | Features ≠ value | Does feature help with job? |
| NPS | General satisfaction | Would you hire us again for this job? |
| Churn rate | Retrospective | Leading indicators of "searching for alternatives" |

### Job Completion Rate

Define what "job done" means and measure:
- % of sessions where job was completed
- Time to first success (Time to Value)
- Repeatability of "hiring" (hire frequency)

---

## Post-Launch Iteration

### Continuous Job Discovery

After launch, keep learning:

**Usage data signals:**
- Features used ≠ Features valued (may use out of necessity)
- Time spent ≠ Job done (frustration can increase time)
- Feature requests often describe solutions, not jobs

**Ongoing research:**
- Interview new customers within 2 weeks of purchase
- Interview churned customers within 1 week of leaving
- Observe actual usage (session recordings, support tickets)
- Track "aha moments" that predict retention

### Iteration Framework

| Signal | What It Means | Action |
|--------|---------------|--------|
| High acquisition, low retention | Win Big Hire, lose Little Hire | Investigate moment of use |
| Feature used but low satisfaction | Functional works, emotional doesn't | Research emotional dimension |
| Unexpected use patterns | Hidden jobs emerging | Interview these users |
| Power users vs. casual users | Different jobs being done | May need segmentation |

---

## Churn Analysis Through JTBD Lens

### Why "Firing" Happens

Customers fire products when:
1. **Job changed** - Circumstances evolved (company grew, life changed)
2. **Better "employee" appeared** - Competitor does job better
3. **Job wasn't being done** - Product never delivered on promise
4. **Friction accumulated** - Too hard to use, not worth the effort
5. **Priorities shifted** - Other jobs became more important

### Churn Interview Framework

**Timing:** Within 1 week of cancellation (memory fresh)

**Questions:**

| Phase | Questions |
|-------|-----------|
| Original hiring | "When you first signed up, what were you hoping to accomplish?" |
| Experience | "How well did we help you with that?" |
| The turn | "When did you start thinking about leaving?" |
| Alternatives | "What will you do instead? How did you find it?" |
| The switch | "What ultimately convinced you to leave?" |
| Retrospective | "If we could change one thing, what would make you stay?" |

### Churn Patterns to Watch

| Pattern | Probable Cause | Investigation |
|---------|----------------|---------------|
| Early churn (<30 days) | Never got job done | Onboarding + activation issues |
| Churn after initial success | Job completed, no ongoing need | Is this a one-time job? |
| Churn after competitor mention | Better employee exists | Competitive analysis |
| Churn with "too complicated" | Friction > value | UX and simplification |
| Churn without replacement | Job deprioritized | Were we targeting right customers? |

### Acting on Churn Insights

**If job changed:** Consider segments, expansion products, or accepting churn as natural
**If competitor wins:** Investigate which dimension they're serving better
**If job wasn't done:** Product or onboarding needs improvement
**If friction accumulated:** UX improvements, training, simplification
**If priorities shifted:** May be targeting wrong customer profile


<!-- ============================================================ -->
<!-- FILE: references/innovation-process.md -->

# JTBD Innovation Process

Systematic methodology for discovering jobs and translating them into successful innovations.


## Table of Contents
1. [Job Hunting: Finding Undiscovered Jobs](#job-hunting-finding-undiscovered-jobs)
2. [Passive vs. Active Job Seeking](#passive-vs-active-job-seeking)
3. [The Job Atlas](#the-job-atlas)
4. [Prototype Testing Through the JTBD Lens](#prototype-testing-through-the-jtbd-lens)
5. [Job Statements: The Right Level of Abstraction](#job-statements-the-right-level-of-abstraction)
6. [From Job to Innovation](#from-job-to-innovation)
7. [Common Innovation Traps](#common-innovation-traps)
8. [Job Discovery Interview Guide](#job-discovery-interview-guide)

---

## Job Hunting: Finding Undiscovered Jobs

### Where Jobs Hide

Jobs worth pursuing are often invisible because:
- Customers don't articulate them (they've adapted)
- Existing categories obscure them (you see products, not jobs)
- Data shows behavior, not motivation

### Five Sources of Job Discovery

#### 1. Workarounds and Compensating Behaviors

**Signal:** People combine products, modify them, or create DIY solutions.

**What to look for:**
- Products used in unintended ways
- Multiple products combined to complete one job
- Time-consuming manual processes
- Spreadsheets and duct-tape solutions

**Interview questions:**
- "Walk me through how you handle [situation] today"
- "What's frustrating about your current approach?"
- "What have you tried that didn't work?"
- "If you could wave a magic wand, what would change?"

**Example:** Milkshake study discovered people "hiring" milkshakes for morning commutes—a workaround for boredom and hunger that bananas and bagels couldn't solve.

#### 2. Non-Consumption

**Signal:** People who should be using a solution but aren't.

**Why people don't consume:**
| Barrier | Example |
|---------|---------|
| Too expensive | Can't afford financial advisor |
| Too complicated | Can't figure out video editing |
| Too time-consuming | Can't commit to full course |
| Requires expertise | Can't navigate tax code |
| Socially unacceptable | Embarrassed to seek help |

**What to look for:**
- Markets that seem "maxed out" but have huge populations not participating
- People who have "given up" on a category
- Simpler alternatives that attract non-users

**Interview approach:**
- "Have you ever considered [category]? Why or why not?"
- "What would make you try something in this area?"
- "What have you heard about [category] that put you off?"

**Example:** Southern New Hampshire University found millions of adults who wanted degrees but couldn't attend traditional college—a massive non-consumption opportunity.

#### 3. Negative Emotions

**Signal:** Frustration, anxiety, fear, or embarrassment around a situation.

**Emotions that signal jobs:**
- Frustration → Job not being done well
- Anxiety → Risk of job failure
- Embarrassment → Social dimension unmet
- Overwhelm → Job too complex

**Interview questions:**
- "What's the hardest part about [situation]?"
- "When do you feel frustrated with [current solution]?"
- "Is there anything you avoid or dread?"
- "What keeps you up at night about [area]?"

**Example:** SNHU discovered adult students' real struggle wasn't academics—it was fear of failure and embarrassment about going back to school.

#### 4. Unusual Uses and Surprising Customers

**Signal:** Customers using your product in unexpected ways, or unexpected customer segments.

**What to investigate:**
- Customer segments you didn't target who are buying
- Features used differently than intended
- Complaints that reveal hidden jobs
- Support tickets that reveal actual use cases

**Questions to ask:**
- "What made you choose us over [expected alternative]?"
- "What were you using before? What was wrong with it?"
- "What job are you really hiring us to do?"

**Example:** Arm & Hammer discovered baking soda was being "hired" for odor absorption, carpet cleaning, and toothpaste—jobs far beyond baking.

#### 5. Moments of Struggle

**Signal:** Specific circumstances where existing solutions fail.

**The Timeline Interview:**

```
First thought → Passive looking → Active search → Decision → Purchase → Experience
```

**Questions for each stage:**

| Stage | Questions |
|-------|-----------|
| First thought | "When did you first realize you needed something? What was happening?" |
| Passive looking | "What alternatives did you notice? Why did you dismiss them?" |
| Active search | "What made you start actively looking? What criteria mattered?" |
| Decision | "What tipped you over the edge to decide? What almost stopped you?" |
| Experience | "Is it doing what you expected? What surprised you?" |

---

## Passive vs. Active Job Seeking

### Passive Seeking

Customer is vaguely aware of a problem but not actively looking for solutions.

**Characteristics:**
- Haven't allocated budget
- Haven't carved out time
- Open to being educated
- Easier to influence (no preconceptions)

**Marketing implications:**
- Content marketing to raise awareness
- Focus on problem articulation
- Lower competition for attention

### Active Seeking

Customer is actively shopping for a solution.

**Characteristics:**
- Researching options
- Set budget (often)
- Clear criteria
- Comparing alternatives

**Marketing implications:**
- More competitive
- Focus on differentiation
- Demonstrate superior job completion

**Key insight:** The best customers are often passive seekers whose jobs you've awakened. They're not shopping—they're discovering they have a need.

---

## The Job Atlas

A comprehensive map of a customer's job ecosystem.

### Elements of the Atlas

**1. Main Job**
The primary progress the customer wants to make.

**2. Related Jobs**
Adjacent jobs that cluster with the main job.

Example (financial planning):
- Main job: Retire comfortably
- Related: Protect family if I die, fund kids' education, manage taxes

**3. Emotional Jobs**
How they want to feel during and after.

**4. Social Jobs**
How they want to be perceived by others.

**5. Consumption Chain Jobs**
Jobs at each stage of using your product:

| Stage | Jobs |
|-------|------|
| Purchase | Find trusted option, feel confident in choice |
| Setup | Get started quickly, not feel stupid |
| Use | Accomplish task, save time |
| Maintain | Keep it working, not waste money |
| Upgrade | Stay current, not fall behind |
| Dispose | Get rid of easily, recoup value |

### Building Your Atlas

1. Interview 10-20 customers using timeline methodology
2. Map all jobs mentioned across interviews
3. Cluster related jobs
4. Identify which jobs are served/underserved
5. Prioritize based on importance and satisfaction gap

---

## Prototype Testing Through the JTBD Lens

### Testing for Job Completion, Not Features

**Wrong question:** "Do you like this feature?"
**Right question:** "Does this help you accomplish [job]?"

### Prototype Testing Framework

**1. Simulate the circumstances**

Don't test in a vacuum. Recreate the context where the job arises.

- Wrong: "Here's a new budgeting app. What do you think?"
- Right: "Imagine it's the end of the month and you're worried about overspending. Here's what you'd see..."

**2. Measure job completion**

| Metric | What It Shows |
|--------|---------------|
| Can they complete the job? | Functional adequacy |
| How long does it take? | Efficiency |
| How do they feel during? | Emotional dimension |
| Would they show others? | Social dimension |
| Would they do it again? | Repeat hire likelihood |

**3. Test the full experience**

Not just the core product—test the entire "hiring" and "using" experience:
- Finding and understanding the product
- Purchasing/signing up
- First use
- Ongoing use
- Moments of difficulty

**4. Compare to current "hires"**

"Would you fire your current solution for this?"

---

## Job Statements: The Right Level of Abstraction

### Too Narrow

"I want to create a to-do list"

**Problem:** Focuses on solution, not job. Misses why they want a list.

### Too Broad

"I want to feel productive"

**Problem:** Too vague to build for. Hundreds of solutions could apply.

### Just Right

"When I'm overwhelmed with tasks and don't know where to start, I want to see my priorities clearly so I can focus on what matters and feel in control of my day."

### The Litmus Test

A good job statement should:
1. Be solution-agnostic (no product names)
2. Include circumstances
3. Include functional, emotional, and social dimensions
4. Be specific enough to build for
5. Be abstract enough to allow innovation

---

## From Job to Innovation

### Step 1: Define the Job Clearly

Use the job statement format:
```
When _____________ [circumstances]
I want to _____________ [progress]
So I can _____________ [outcome]
```

### Step 2: Map Current "Employees"

What do people currently hire to do this job?
- Direct competitors (same category)
- Indirect competitors (different category, same job)
- Non-consumption (doing nothing)
- DIY/workarounds

### Step 3: Identify Performance Gaps

Where do current solutions fall short?

| Dimension | Current Solution | Gap |
|-----------|------------------|-----|
| Functional | Mostly works | Takes too long |
| Emotional | Creates anxiety | Want to feel confident |
| Social | Embarrassing | Want to look smart |

### Step 4: Design for the Gap

Build experiences that address unmet dimensions.

**Questions:**
- How can we do the functional job faster/better/cheaper?
- How can we make the emotional experience better?
- How can we help with the social dimension?

### Step 5: Test Against the Job

Return to customers:
- "Does this help you make the progress you wanted?"
- "Would you fire your current solution for this?"
- "What's still missing?"

---

## Common Innovation Traps

### The Feature Factory Trap

**Symptom:** Shipping features without connecting them to jobs.

**Fix:** Every feature must answer: "What job does this help complete?"

### The Correlation Trap

**Symptom:** "Our best customers are women 25-34, so let's target them."

**Problem:** Demographics correlate with jobs but don't explain them.

**Fix:** Find the job that women 25-34 happen to have, then target anyone with that job.

### The Technology-First Trap

**Symptom:** "We built this cool AI—let's find a use case."

**Fix:** Start with jobs, then ask if your technology serves them better.

### The Competitor-Copying Trap

**Symptom:** "Competitor added X, so we should too."

**Fix:** Ask what job X serves. If that's not your customers' priority job, don't copy.

---

## Job Discovery Interview Guide

### Preparation

- Recruit recent purchasers (within 1-2 weeks)
- 45-60 minutes per interview
- Record with permission
- Prepare timeline visualization

### Opening (5 min)

"I'd love to understand how you came to use [product]. Not to sell you anything—just to learn about your experience."

### First Thought (10 min)

- "When did you first realize you might need something like this?"
- "What was going on in your life at that time?"
- "What triggered that thought?"

### Passive Looking (10 min)

- "What did you do after that first thought?"
- "What alternatives did you consider?"
- "Why didn't you act on it right away?"

### Active Search (10 min)

- "What made you start seriously looking?"
- "What changed?"
- "What were you comparing?"
- "What criteria mattered most?"

### Purchase Moment (10 min)

- "Walk me through the moment you decided to buy."
- "Where were you? Who were you with?"
- "What finally convinced you?"
- "What almost stopped you?"

### Experience (10 min)

- "Is it doing what you expected?"
- "What surprised you?"
- "What's still frustrating?"
- "Would you hire it again?"

### Closing

- "If you could change one thing, what would it be?"
- "What would make this perfect for your situation?"


<!-- ============================================================ -->
<!-- FILE: references/organizational-change.md -->

# Organizational Change for JTBD

Overcoming resistance, building jobs-oriented organizations, and avoiding the feature-factory trap.


## Table of Contents
1. [Common Objections to JTBD](#common-objections-to-jtbd)
2. [The Feature-Factory Trap](#the-feature-factory-trap)
3. [Getting Executive Buy-In](#getting-executive-buy-in)
4. [Building a Jobs-Oriented Organization](#building-a-jobs-oriented-organization)
5. [Change Management Playbook](#change-management-playbook)
6. [Handling Resistance](#handling-resistance)
7. [Measuring Adoption](#measuring-adoption)

---

## Common Objections to JTBD

### "We already know our customers"

**The objection:** "We've been in this business for years. We know what customers want."

**The reality:** You know what customers *say* they want and what they *do*. You may not know *why* they do it.

**Counter:**
- "Great—let's validate that knowledge. If we're right, research will confirm it quickly."
- "When was the last time we talked to customers about their struggles, not our product?"
- "Do we know why customers choose competitors, or why non-customers don't buy?"

### "Jobs theory is too abstract"

**The objection:** "This sounds like academic theory. We need practical action."

**The reality:** JTBD is extremely practical—it tells you what to build and how to market.

**Counter:**
- "Let me show you a job statement for our product. Does this match how we talk about it?"
- "Here's how [successful company] used JTBD to [specific outcome]."
- "What if we ran one customer interview using this method and compared insights?"

### "We don't have time for research"

**The objection:** "We need to ship features, not conduct research."

**The reality:** Shipping the wrong features wastes far more time than research.

**Counter:**
- "How much time did we spend building [feature that didn't work]?"
- "Five customer interviews take ~10 hours. What's the cost of a failed launch?"
- "We can learn the job from 10 interviews. We can't learn it from guessing."

### "Our data tells us what to build"

**The objection:** "We have analytics. We know what users do."

**The reality:** Data shows *what* users do, not *why*. Jobs research explains the why.

**Counter:**
- "Data shows users drop off at step 3. Do we know why?"
- "Our most-used feature might not be our most-valued feature. Data can't tell us."
- "Correlation ≠ causation. We see patterns but don't understand motivations."

### "Our roadmap is set"

**The objection:** "Leadership has already decided what we're building."

**The reality:** JTBD doesn't change what you build—it changes how you build and position it.

**Counter:**
- "Let's use jobs thinking to make sure we build [planned feature] the right way."
- "Understanding the job might reveal quick wins within current plans."
- "We can influence future roadmaps even if this quarter is set."

---

## The Feature-Factory Trap

### What It Looks Like

A feature factory is an organization that:
- Measures success by features shipped, not outcomes achieved
- Builds what stakeholders request without validating need
- Competes by feature matching competitors
- Has roadmaps full of features without hypotheses
- Celebrates launches, not impacts

### Why It Happens

| Cause | Dynamic |
|-------|---------|
| Easier to measure | "Did we ship it?" is binary; "Did it help?" is nuanced |
| Stakeholder demands | "Important person X wants feature Y" |
| Competitor pressure | "They have it, we need it" |
| Customer requests | "Customer asked for X" (but didn't explain job) |
| Short-term thinking | Features feel like progress |

### The Costs

- **Wasted development:** Features nobody uses
- **Product bloat:** Complexity without value
- **Technical debt:** Maintaining unused code
- **Team demoralization:** Shipping without impact
- **Customer confusion:** Product does everything, nothing well

### Breaking Free

**Step 1: Change the conversation**

| Instead of | Ask |
|------------|-----|
| "What features should we build?" | "What jobs aren't being well-served?" |
| "What did the customer request?" | "What job is the customer trying to do?" |
| "What does the competitor have?" | "What job does that feature serve? Do our customers have that job?" |
| "Did we ship it?" | "Did it help customers make progress?" |

**Step 2: Change the metrics**

| Feature-Factory Metrics | Jobs-Oriented Metrics |
|------------------------|----------------------|
| Features shipped | Customer outcomes improved |
| Velocity | Value delivered |
| Usage | Job completion rate |
| NPS | Would you hire us again? |

**Step 3: Change the process**

Before greenlighting any feature:
1. What job does this serve?
2. Who has this job? How many?
3. How well is the job being served today?
4. How will we measure if this helps?

---

## Getting Executive Buy-In

### Speaking Their Language

Executives care about:
- Revenue growth
- Market share
- Competitive advantage
- Customer acquisition/retention
- Resource efficiency

**Frame JTBD in these terms:**

| JTBD Concept | Executive Translation |
|--------------|----------------------|
| Understanding the job | Reduce failed product launches |
| Job-based segmentation | Find underserved market opportunities |
| Competitive analysis | Identify sustainable differentiation |
| Job-oriented metrics | Improve customer retention |

### Making the Business Case

**Case 1: Failed features**
"Last year we shipped 12 major features. 3 moved metrics. JTBD research could have identified which 3 before we built all 12."

**Case 2: Churn analysis**
"Customers leave because we're not doing their job. Exit interviews reveal jobs we didn't know about. What if we knew before they left?"

**Case 3: Competitive loss**
"We lose deals to [competitor]. Is it features or job understanding? Interviews with lost customers could tell us."

**Case 4: Market expansion**
"Our market seems saturated. JTBD reveals non-consumers with the same jobs. That's greenfield opportunity."

### The Pilot Proposal

Start small to prove value:
1. One focused research project (10 interviews, 2 weeks)
2. One product decision influenced by findings
3. Measure the outcome
4. Report back with concrete results

---

## Building a Jobs-Oriented Organization

### Team Structure

**Option 1: Embedded researchers**
- Researchers on each product team
- Continuous discovery, integrated with development
- Best for: Large organizations, complex products

**Option 2: Central research team**
- Shared research capability serving all products
- Standardized methodology, cross-product insights
- Best for: Multiple products, resource constraints

**Option 3: Everyone does research**
- Product managers, designers, engineers all interview
- Research is a skill, not a role
- Best for: Small teams, startups

### Cultural Practices

**Regular customer exposure:**
- Monthly customer interviews for every PM
- Recordings shared team-wide
- "Customer of the week" highlights

**Decision-making rituals:**
- "What job does this serve?" in every roadmap discussion
- Job canvas for every major initiative
- Retrospectives include job validation

**Metrics and reviews:**
- Quarterly job completion metrics
- OKRs connected to customer progress
- Celebrate outcomes, not outputs

### Knowledge Management

**Job documentation:**
- Job atlas maintained and updated
- Interview insights aggregated
- Competitive job mapping shared

**Searchable repository:**
- All interview notes and recordings
- Tagged by job, circumstance, dimension
- Accessible to entire organization

---

## Change Management Playbook

### Phase 1: Awareness (Weeks 1-4)

**Activities:**
- Present JTBD concepts to leadership
- Share case studies relevant to your business
- Identify internal champions
- Conduct one pilot research project

**Milestone:** Leadership agrees to pilot, one team engaged

### Phase 2: Pilot (Weeks 5-12)

**Activities:**
- Train pilot team on JTBD methodology
- Conduct 10-15 customer interviews
- Document job findings
- Apply findings to one product decision
- Measure results

**Milestone:** Pilot produces actionable insights, one decision improved

### Phase 3: Expansion (Months 4-6)

**Activities:**
- Share pilot results broadly
- Train additional teams
- Establish research operations
- Build job documentation
- Connect to roadmap process

**Milestone:** Multiple teams practicing, methodology documented

### Phase 4: Integration (Months 7-12)

**Activities:**
- Jobs language in all product discussions
- Metrics shifted to job completion
- Hiring includes research skills
- Continuous discovery established

**Milestone:** JTBD is "how we work," not "that initiative"

---

## Handling Resistance

### From Engineers

**Concern:** "This is just going to change requirements mid-sprint."

**Response:**
- JTBD happens before sprint planning, not during
- Better job understanding = fewer requirement changes later
- You'll build things people actually use

### From Sales

**Concern:** "Customers tell me what they want. I don't need research."

**Response:**
- Customer requests are input, not output
- Understanding why they want it helps you sell better
- Competitor feature requests aren't always right

### From Marketers

**Concern:** "We already have personas and segments."

**Response:**
- Jobs complement personas with motivation
- Circumstance-based targeting often outperforms demographic
- Job statements make better copy than feature lists

### From Product Managers

**Concern:** "I don't have time for research—I need to ship."

**Response:**
- Five interviews take less time than one failed feature
- Research prevents building the wrong thing
- Good PMs always talk to customers; this just structures it

---

## Measuring Adoption

### Leading Indicators

| Indicator | Sign of Progress |
|-----------|------------------|
| Customer interviews conducted | Research is happening |
| Job statements documented | Learning is being captured |
| Decisions citing job research | Research is influencing work |
| Job questions in meetings | Language is changing |

### Lagging Indicators

| Indicator | Sign of Impact |
|-----------|----------------|
| Feature success rate | Building right things |
| Customer satisfaction | Serving jobs better |
| Retention/churn | Jobs being done |
| Time to value | Onboarding aligned to jobs |

### Anti-Patterns to Watch

- "Job-washing": Using jobs language without doing research
- "One and done": Research project that doesn't continue
- "Cherry-picking": Only sharing findings that support existing plans
- "Performative interviews": Going through motions without learning
