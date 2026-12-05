<!-- النص الكامل لمهارة drive-motivation من wondelai/skills عبر w-skills (436074a)، دون تعديل: SKILL.md أولًا، ثم ملفات references/ بترتيبها (7). الروابط النسبية مثل references/x.md تعني القسم «FILE: references/x.md» في هذا الملف. -->

---
name: drive-motivation
description: 'Design motivation systems using Autonomy, Mastery, and Purpose (AMP) for products and teams. Use when the user mentions "intrinsic motivation", "gamification isnt working", "rewards arent working", "autonomy", "mastery", "purpose-driven", "my team is disengaged", or "how do I motivate people". Also trigger when designing onboarding progression, fixing broken gamification, or building team structures that sustain high performance. Covers why carrot-and-stick fails and how to build progress systems. For habit-forming product loops, see hooked-ux. For retention behavior design, see improve-retention.'
license: MIT
metadata:
  author: wondelai
  version: "1.4.0"
---

# Drive Motivation Framework

Design motivation systems for products, teams, and organizations using the science of intrinsic motivation.

## Core Principle

**The secret to high performance isn't rewards and punishment — it's the deeply human need to direct our own lives, learn and create new things, and do better for ourselves and our world.** For any task requiring even rudimentary cognitive effort, external rewards either don't work or actively worsen performance. Intrinsic motivation — Autonomy, Mastery, Purpose (AMP) — drives lasting engagement.

## Scoring

**Goal: 10/10.** Score any motivation system (product features, team incentives, gamification, engagement loops) against the [Quick Diagnostic](#quick-diagnostic): start at 5, add 1 for each of the first five rows answered "yes," then **subtract 2 if the sixth row is also "yes"** — an "if-then" reward doing the motivating crowds out the rest. Bands:

- **9-10** — autonomy, mastery, and purpose all present; no if-then crowding-out.
- **5-6** — one pillar carries the system; the other two are weak or extrinsic.
- **≤3** — relies on rewards, mandates, or controlling behaviors; intrinsic motivation absent.

Always state the current score, which diagnostic rows failed, and the specific fixes to reach 10/10.

## Motivation 1.0, 2.0, and 3.0

| Version | Core Assumption | Approach | Era |
|---------|----------------|----------|-----|
| **1.0** | Humans are biological | Survival drives | Pre-industrial |
| **2.0** | Humans respond to rewards/punishments | Carrot and stick | Industrial age |
| **3.0** | Humans seek autonomy, mastery, purpose | Intrinsic motivation | Knowledge economy |

### The Seven Deadly Flaws of Extrinsic Rewards

"If-then" rewards ("If you do X, then you get Y"):

| Flaw | Mechanism | Example |
|------|-----------|---------|
| **1. Extinguish intrinsic motivation** | Turns play into work | Kids paid to draw stopped drawing when payments stopped |
| **2. Diminish performance** | Narrow focus, reduce creativity | Candle problem: rewarded group performed worse |
| **3. Crush creativity** | Reward focus replaces exploration | Commissioned art rated less creative |
| **4. Crowd out good behavior** | Financial framing replaces moral framing | Day-care late fee: lateness increased (became a "service") |
| **5. Encourage cheating** | Goal fixation invites shortcuts | Wells Fargo fake accounts |
| **6. Become addictive** | Bigger rewards needed over time | Last year's bonus = this year's expectation |
| **7. Foster short-term thinking** | Optimize for the reward period | Quarterly bonuses → quarterly thinking |

**The boundary:** extrinsic rewards work only for routine, algorithmic tasks with no intrinsic interest. For creative work, complex problem-solving, or long-term engagement, they backfire.

See [references/extrinsic-rewards.md](references/extrinsic-rewards.md) when a reward or incentive scheme is backfiring — the named studies behind each flaw and a decision rule for when rewards are safe to use.

## The Three Pillars: Autonomy, Mastery, Purpose

### 1. Autonomy

**Core concept:** The desire to direct our own lives — choice over what, when, how, and with whom. Autonomy ≠ independence: people can act with choice while staying interdependent with a team.

**The Four T's of Autonomy:**

| Dimension | Question | Example |
|-----------|----------|---------|
| **Task** | What do I work on? | Google's 20% time, Atlassian ShipIt days |
| **Time** | When do I work? | Flexible hours, no mandatory meetings |
| **Technique** | How do I do it? | Choose tools, methods, approach |
| **Team** | Who do I work with? | Self-forming teams |

**Product applications:**

| Context | Autonomy Killer | Autonomy Enabler |
|---------|----------------|-------------------|
| **Onboarding** | Forced linear tutorial | Choose your path, skip steps |
| **Content** | Algorithm-only feed | User-controlled feeds, filters |
| **Workflow** | Rigid process, feature bloat | Custom automations, show/hide, progressive disclosure |

**Autonomy violations:** "You must complete X before Y", unskippable tutorials, mandatory notifications, and forced single paths through the experience.

See [references/autonomy.md](references/autonomy.md) when designing onboarding, feeds, or workflow controls — full Four T's patterns plus the autonomy audit checklist.

### 2. Mastery

**Core concept:** The desire to get better at something that matters. Mastery is a mindset, not a destination — it's asymptotic, and the joy is in the pursuit.

**Three laws of mastery:**

- **Mastery is a mindset** — ability is developed, not fixed (Dweck's growth mindset). Frame failures as learning, not judgment.
- **Mastery is a pain** — it demands effort and deliberate practice. Flow (Csikszentmihalyi) lives between boredom and anxiety, so calibrate challenge to skill level.
- **Mastery is asymptotic** — users never fully arrive. Always offer a next level, next challenge.

**Flow conditions:** clear goals, immediate feedback, challenge/skill balance, sense of control.

**Product applications:**

| Context | Mastery Design | Example |
|---------|---------------|---------|
| **Progress** | Visible skill development | GitHub contribution graph, Duolingo levels |
| **Difficulty** | Adaptive challenge | Games that adjust to player skill |
| **Feedback** | Immediate, clear signals | Grammarly real-time writing analysis |

**Mastery violations:** flat difficulty that never adapts, and failure that is punished rather than framed as learning.

See [references/mastery.md](references/mastery.md) when designing progress, difficulty, or feedback systems — flow-state calibration, deliberate practice, and the mastery audit checklist.

### 3. Purpose

**Core concept:** The yearning to act in service of something larger than ourselves. Purpose is the context for the other two pillars — without it, autonomy is directionless and mastery hollow.

**Three expressions of purpose:**

| Expression | How It Manifests | Example |
|-----------|-----------------|---------|
| **Goals** | Purpose-driven objectives | TOMS: every purchase helps a person in need |
| **Words** | Language of purpose, not profit | "Associates" not "employees", "community" not "users" |
| **Policies** | Actions that demonstrate purpose | Patagonia: "Don't Buy This Jacket" |

**Product applications:**

| Context | Purpose Design | Example |
|---------|---------------|---------|
| **Impact** | Show the user's contribution | Wikipedia edit counter, Kiva lending impact |
| **Community** | Connect to something bigger | Open source contributions, community goals |
| **Values** | Align product with beliefs | Ecosia: "Search the web to plant trees" |

**Purpose prescriptions:** show aggregate impact ("Together, our users have saved 1M hours"), connect individual actions to collective outcomes, and celebrate meaningful milestones over vanity metrics.

See [references/purpose.md](references/purpose.md) when wiring impact, community, or values features — Goals/Words/Policies patterns and the purpose audit checklist.

## AMP Applied: Product Design

### Gamification Done Right vs. Wrong

| Principle | Bad (Extrinsic) | Good (Intrinsic) |
|-----------|-----------------|-------------------|
| **Autonomy** | Forced challenges, mandatory participation | Opt-in, chosen challenges |
| **Mastery** | Points for everything, trivial badges | Skill-based progression, meaningful milestones |
| **Purpose** | Pointless competition, discouraging leaderboards | Community contribution, personal growth |

**Example — Duolingo:** autonomy (choose language, pace, topics), mastery (adaptive difficulty, skill levels), purpose ("learn a language to connect with people"). Caution: streaks can shift from intrinsic mastery to extrinsic loss aversion.

### Team Motivation

| Principle | Manager Action | Example |
|-----------|---------------|---------|
| **Autonomy** | Hand over task, time, technique, team | "Here's the goal. How you get there is up to you." |
| **Mastery** | Provide challenge, feedback, growth | Stretch assignments, mentorship, learning budget |
| **Purpose** | Connect work to mission | "Here's why this matters for our customers" |

### Compensation and Incentives

Pay people enough to take money off the table — fair, ideally above-market — then focus on AMP; beyond "enough," more money doesn't increase motivation. Prefer "now-that" rewards (unexpected recognition after the fact: "You hit target! Here's a bonus.") over "if-then" rewards ("If you hit target, you get a bonus"), which create pressure and short-term thinking.

See [references/applications.md](references/applications.md) when applying AMP to a concrete gamification, team-management, or compensation design — worked examples and escalation tables.

## Type I vs. Type X Behavior

| Type X (Extrinsic) | Type I (Intrinsic) |
|--------------------|---------------------|
| Fueled by external rewards | Fueled by autonomy, mastery, purpose |
| Seeks external recognition | Seeks inherent satisfaction |
| Short-term focus, fixed mindset | Long-term focus, growth mindset |

Design products and teams that cultivate Type I behavior: it's made, not born; it doesn't disdain money or recognition; it's renewable; and it promotes well-being.

See [references/type-i.md](references/type-i.md) when shifting a team or user base from Type X to Type I — the full behavioral contrast and conversion tactics. For real-world AMP programs (Atlassian ShipIt, 3M, ROWE, Duolingo, Wikipedia), see [references/case-studies.md](references/case-studies.md).

## Common Mistakes

| Mistake | Why It Fails | Fix |
|---------|-------------|------|
| **Points for everything** | Crowds out intrinsic motivation | Reserve rewards for meaningful milestones |
| **Mandatory participation** | Kills autonomy | Make engagement opt-in |
| **Same challenge for everyone** | No flow — boredom or anxiety | Adaptive difficulty matching |
| **No visible progress** | Mastery is invisible | Progress indicators, skill tracking |
| **Missing "why"** | Actions feel meaningless | Connect every feature to purpose |
| **If-then bonuses** | Short-term thinking, gaming | Pay fairly; use "now-that" rewards; focus on AMP |

## Quick Diagnostic

Audit any motivation system:

| Question | If No | Action |
|----------|-------|--------|
| Can users choose what/when/how? | Autonomy violation | Add choices, flexibility, customization |
| Can users see their progress? | No mastery signal | Add progress tracking, skill levels |
| Is challenge matched to skill? | Boredom or anxiety | Implement adaptive difficulty |
| Is there immediate feedback? | Can't improve | Add real-time response to actions |
| Does the user know WHY this matters? | No purpose | Connect to mission, show impact |
| Are we using "if-then" rewards? | Extrinsic crowding-out | Switch to "now-that" or intrinsic design |

## Further Reading

Based on Daniel Pink's research on motivation science:

- [*"Drive: The Surprising Truth About What Motivates Us"*](https://www.amazon.com/Drive-Surprising-Truth-About-Motivates/dp/1594484805?tag=wondelai00-20) by Daniel H. Pink
- [*"To Sell Is Human"*](https://www.amazon.com/Sell-Human-Surprising-Moving-Others/dp/1594631905?tag=wondelai00-20) by Daniel H. Pink (applying motivation to sales and persuasion)

## About the Author

**Daniel H. Pink** is the author of seven books, including four New York Times bestsellers. *Drive*, translated into 40+ languages, changed how organizations think about motivation, and his TED Talk on motivation science is among the most-viewed of all time. He was previously chief speechwriter for Vice President Al Gore.


<!-- ============================================================ -->
<!-- FILE: references/applications.md -->

# AMP Applied: Practical Applications of Autonomy, Mastery, and Purpose

This reference translates the AMP framework from theory into practice across six domains: product gamification, team management, onboarding, education, health/fitness, and productivity tools. Each section includes specific design patterns, transformation examples, and implementation checklists.

## AMP Applied to Product Design and Gamification

### Wrong Gamification (Motivation 2.0)

Most gamification implementations fail because they bolt extrinsic reward mechanics onto products without addressing intrinsic motivation. This is "chocolate-covered broccoli" -- the wrapper doesn't change the experience.

| Extrinsic Mechanic | Why It Fails | What Users Actually Feel |
|--------------------|-------------|-------------------------|
| Points for every action | Devalues meaningful achievement | "These points are meaningless" |
| Badges for trivial tasks | No connection to real skill | "I got a badge for clicking a button" |
| Global leaderboards | 99% of users can never compete | "I'll never catch up, why try" |
| Daily login rewards | Trains habit without value | "I'm only here for the reward" |
| Time-limited challenges | Creates anxiety, not engagement | "I'm stressed, not motivated" |
| Social pressure mechanics | Guilt-driven, not interest-driven | "Stop telling me my friends are ahead" |

### Right Gamification (Motivation 3.0)

Intrinsic gamification designs for autonomy, mastery, and purpose -- the game mechanics serve the user's growth, not the product's metrics.

| AMP Principle | Design Pattern | Example |
|---------------|---------------|---------|
| **Autonomy** | Choose your own challenges | Habitica: pick which habits to track |
| **Autonomy** | Multiple paths to goals | Duolingo: choose topic order |
| **Autonomy** | Opt-in competitions | Strava: join challenges voluntarily |
| **Mastery** | Skill-based progression | Codecademy: unlock harder problems as skills grow |
| **Mastery** | Adaptive difficulty | Chess.com: matchmaking by skill rating |
| **Mastery** | Meaningful feedback | Grammarly: specific, actionable writing suggestions |
| **Purpose** | Community contribution | Stack Overflow: helping others learn |
| **Purpose** | Collective goals | Foldit: solving protein structures for science |
| **Purpose** | Impact visibility | Ecosia: tree counter per user |

### Gamification Audit

| Question | If "No" | Action |
|----------|---------|--------|
| Can users choose which challenges to pursue? | No autonomy | Add challenge selection or opt-in |
| Does difficulty adapt to the user's skill? | No flow state | Implement adaptive difficulty |
| Is progress tied to genuine skill development? | Vanity metrics | Redesign progress to reflect real competence |
| Do users understand why the activity matters? | No purpose | Connect activities to meaningful outcomes |
| Would users engage without the rewards? | Extrinsic dependency | Reduce rewards, strengthen intrinsic design |

## AMP Applied to Team Management and Incentives

### The AMP Manager Framework

| Principle | Traditional Manager (2.0) | AMP Manager (3.0) |
|-----------|--------------------------|-------------------|
| **Autonomy** | "Do it this way, by this time" | "Here's the goal. How you get there is your call." |
| **Mastery** | Annual performance review | Continuous feedback, stretch goals, learning budget |
| **Purpose** | "Hit these numbers" | "Here's why this work matters for our customers" |

### Team Meeting Redesign

| Meeting Element | Motivation 2.0 Version | Motivation 3.0 Version |
|----------------|----------------------|----------------------|
| **Status update** | "Report your metrics" | "What did you learn this week?" |
| **Goal setting** | "Here are your targets" | "What do you want to tackle next?" |
| **Problem solving** | "Here's what you should do" | "What approaches have you considered?" |
| **Recognition** | "Top performer this month is..." | "Who helped you grow this week?" |
| **Planning** | "Here's the roadmap you'll execute" | "What should we prioritize and why?" |

### Incentive Redesign: From "If-Then" to "Now-That"

Transform controlling incentive structures into autonomy-supportive ones.

| Current "If-Then" | Transformed "Now-That" | Why It's Better |
|-------------------|----------------------|-----------------|
| "Hit 100% of quota, get 20% bonus" | Pay competitive base. Offer unexpected bonuses for exceptional work | Removes metric gaming; rewards genuine contribution |
| "Complete training by Friday, get gift card" | Make training genuinely useful. Celebrate completion with recognition | Learning becomes valuable in itself |
| "Log 40 hours, get paid" | Evaluate output, not hours. Offer flexible schedules | Focus shifts from attendance to results |
| "Refer a candidate, get $5,000" | Build a culture people want to recommend. Recognize referrers personally | Referrals come from genuine belief, not bounty hunting |
| "5-star customer rating, get bonus" | Train for genuine service. Share customer impact stories | Service becomes authentic, not performative |

## AMP Applied to Onboarding

### Product Onboarding

| Stage | Motivation 2.0 (Extrinsic) | Motivation 3.0 (Intrinsic) |
|-------|---------------------------|---------------------------|
| **Welcome** | "Complete these 10 steps for a badge" | "Here's why this product exists and what you can build with it" |
| **First task** | "Click here, then here, then here" | "Choose what you'd like to explore first" |
| **Progress** | "3 of 10 steps complete" | "You just created your first [meaningful output]" |
| **Engagement** | "Come back tomorrow for a reward" | "Here's what you can do next (when you're ready)" |
| **Mastery** | "You've earned the beginner badge" | "You've learned [specific skill]. Ready to try [next challenge]?" |

### Onboarding Checklist (AMP-Aligned)

- [ ] Users understand the "why" before the "how" (purpose first)
- [ ] Users can choose their starting point (task autonomy)
- [ ] Users can skip or speed through content they already know (technique autonomy)
- [ ] The first meaningful accomplishment happens within 2 minutes (mastery signal)
- [ ] Difficulty increases gradually based on user behavior (adaptive mastery)
- [ ] The onboarding connects to a larger goal or community (purpose)
- [ ] No rewards are promised for completion (avoid extrinsic conditioning)
- [ ] The experience itself is valuable, not just a gate to the product

### Employee Onboarding

| Week | Motivation 2.0 Approach | Motivation 3.0 Approach |
|------|------------------------|------------------------|
| **Week 1** | Compliance paperwork, mandatory orientation videos | Meet the team, understand the mission, choose your first project |
| **Week 2** | Shadow someone, follow the manual | Pair with a mentor (self-selected), contribute something small |
| **Week 3** | More training modules, compliance tests | Ship something real, get feedback, adjust |
| **Week 4** | Formal evaluation of onboarding completion | Reflection: "What energized you? What do you want to learn next?" |

## AMP Applied to Education and Learning Products

### Motivation Failures in Traditional Education

| Traditional Pattern | AMP Problem | Intrinsic Alternative |
|--------------------|-------------|----------------------|
| Grades as primary feedback | Extrinsic reward replaces love of learning | Narrative feedback on growth and next steps |
| Standardized curriculum for all | Zero task or technique autonomy | Choice boards, self-directed projects |
| One-pace-fits-all | No flow state (bored or anxious) | Adaptive pacing based on demonstrated understanding |
| Rank-ordered class lists | Competition replaces collaboration | Personal progress tracking |
| "Study this because it's on the test" | No purpose connection | "Study this because it lets you [meaningful outcome]" |

### Learning Product Design Patterns

| AMP Pillar | Design Pattern | Product Example |
|-----------|---------------|-----------------|
| **Autonomy** | Choose learning path | Coursera: select courses freely |
| **Autonomy** | Set own pace | Khan Academy: self-paced progress |
| **Autonomy** | Choose practice mode | Duolingo: stories, lessons, or practice |
| **Mastery** | Spaced repetition | Anki: optimize review timing |
| **Mastery** | Adaptive difficulty | Brilliant.org: problems scale to skill |
| **Mastery** | Skill visualization | Codecademy: skill tree progress |
| **Purpose** | Real-world application | freeCodeCamp: build projects for nonprofits |
| **Purpose** | Community teaching | Stack Overflow: learn by helping others |
| **Purpose** | Goal connection | Duolingo: "Learn Spanish to talk to your grandmother" |

## AMP Applied to Health and Fitness Products

### Common Motivation Failures

| Extrinsic Approach | Why It Fails | AMP Alternative |
|-------------------|-------------|-----------------|
| Calorie counting as primary metric | Turns eating into accounting; kills food enjoyment | Focus on energy levels, how food makes you feel |
| Step count leaderboards | Discourages non-competitive users | Personal progress and adaptive goals |
| Before/after weight photos | Extrinsic appearance motivation fades | Focus on what your body can do (mastery) |
| Streak penalties | Anxiety-driven; one missed day = "I failed" | Celebrate consistency trends, not perfection |
| Social shame ("Your friend ran 5 miles") | Guilt-based motivation backfires | "Your friend ran 5 miles -- want to join a run together?" |

### AMP Health Product Patterns

| Pillar | Pattern | Implementation |
|--------|---------|----------------|
| **Autonomy** | Choose your workout style | Users select from yoga, running, weights, etc. |
| **Autonomy** | Flexible scheduling | "Work out when it fits your day" vs. "Your workout is at 7am" |
| **Autonomy** | Opt-in social features | Share if you want, compete if you want |
| **Mastery** | Progressive difficulty | Gradually harder workouts as fitness improves |
| **Mastery** | Skill milestones | "You can now do 10 pushups -- let's work toward 15" |
| **Mastery** | Form feedback | AI-powered form correction (Mirror, Tempo) |
| **Purpose** | Health narrative | "Build strength so you can play with your kids" |
| **Purpose** | Community challenges | "Together, our community ran 1M miles this month" |
| **Purpose** | Charity tie-ins | "Every mile you run, we donate $1 to [cause]" (Charity Miles) |

## AMP Applied to Productivity Tools

### Why Productivity Tools Lose Users

Most productivity tools fail at retention because they rely on extrinsic mechanics (task completion streaks, productivity scores) instead of intrinsic motivation.

| Extrinsic Trap | Why Users Abandon | AMP Fix |
|---------------|-------------------|---------|
| Productivity scores | Feels like surveillance, not support | Show what you accomplished, not how "productive" you were |
| Task completion gamification | Checking boxes replaces meaningful work | Help users connect tasks to goals that matter to them |
| Notification bombardment | Loss of control over attention | User-controlled notification cadence and channels |
| Rigid workflow enforcement | One-size-fits-all kills autonomy | Flexible, customizable workflows |
| Feature overload | Overwhelm prevents mastery | Progressive disclosure, learn as you go |

### AMP Productivity Patterns

| Pillar | Pattern | Example Tool |
|--------|---------|-------------|
| **Autonomy** | Customizable workspace | Notion: build any system you want |
| **Autonomy** | Multiple input methods | Todoist: keyboard, voice, email, API |
| **Autonomy** | Integration choice | Zapier: connect the tools you prefer |
| **Mastery** | Templates that teach | Airtable: templates that demonstrate best practices |
| **Mastery** | Progressive complexity | Figma: simple tools first, advanced features discoverable |
| **Mastery** | Keyboard shortcut progression | VS Code: visual actions first, keyboard shortcuts as mastery grows |
| **Purpose** | Goal connection | Asana: link tasks to team objectives |
| **Purpose** | Impact visualization | GitHub: contribution graph shows collective building |
| **Purpose** | Team awareness | Linear: shared progress toward product milestones |

## Compensation Design: Pay Enough to Take Money Off the Table

### Pink's Compensation Framework

**Step 1: Ensure baseline fairness.** Pay at or above market rate. If compensation is perceived as unfair, no amount of AMP design will overcome resentment.

**Step 2: Remove contingent rewards.** Eliminate or minimize "if-then" bonus structures for creative and cognitive work.

**Step 3: Focus on AMP.** Once money is off the table, invest in autonomy, mastery, and purpose.

### Compensation Models Compared

| Model | AMP Alignment | Risk |
|-------|--------------|------|
| **High base, no bonus** | Strong autonomy (no metric gaming) | May feel "flat" to high performers |
| **High base + profit sharing** | Good purpose alignment (shared success) | Individuals can't control company profit |
| **High base + discretionary bonus** | Good if truly discretionary ("now-that") | Becomes "if-then" if predictable |
| **Low base + high commission** | Poor: creates extrinsic dependency | Short-term thinking, gaming, burnout |
| **Salary + equity** | Good purpose alignment (long-term) | Only motivating if equity is meaningful |

### Pay Transparency

| Approach | Benefit | Risk |
|----------|---------|------|
| Full transparency (Buffer model) | Eliminates pay-based resentment; signals trust | Difficult to implement retroactively; social comparison |
| Band transparency | People know the range for their role | Less trust than full, but easier to manage |
| No transparency | None | Breeds suspicion, resentment, and gossip |

## "If-Then" to "Now-That" Transformation Examples

### Sales Team

| Before (If-Then) | After (Now-That) |
|-------------------|-----------------|
| "Close 10 deals this month, get $2,000 bonus" | Competitive base salary. Quarterly recognition for exceptional contributions. Unexpected bonuses for going above and beyond. |
| **Result:** Reps rush low-quality deals, offer unauthorized discounts, compete against teammates | **Result:** Reps focus on customer relationships, collaborate on complex deals, build long-term value |

### Engineering Team

| Before (If-Then) | After (Now-That) |
|-------------------|-----------------|
| "Ship feature by Friday, get spot bonus" | Fair salary. 20% time for self-directed projects. After shipping, team celebration and unexpected bonus for exceptional effort. |
| **Result:** Corners cut, technical debt accumulates, quality suffers | **Result:** Sustainable pace, higher quality, intrinsic pride in work |

### Customer Support Team

| Before (If-Then) | After (Now-That) |
|-------------------|-----------------|
| "Resolve 50 tickets/day, maintain performance rating" | Competitive base. Autonomy in how to handle customers. After exceptional quarters, surprise team experience or individual recognition. |
| **Result:** Rush through tickets, low resolution quality, gaming metrics | **Result:** Genuine care for customers, creative problem-solving, higher satisfaction scores |

## Implementation Checklist for AMP in Any Product

### Phase 1: Audit Current State

- [ ] List all extrinsic reward mechanics currently in the product
- [ ] Identify which rewards are "if-then" (announced, contingent) vs. "now-that" (unexpected)
- [ ] Survey users: "Would you use this product without [reward X]?"
- [ ] Map which features support autonomy, mastery, or purpose (and which don't)
- [ ] Identify the top 3 motivation killers in the current experience

### Phase 2: Remove or Transform Extrinsic Mechanics

- [ ] Convert "if-then" rewards to "now-that" where possible
- [ ] Remove rewards that have become expected (and thus extrinsic)
- [ ] Eliminate punitive mechanics (losing progress, streak penalties)
- [ ] Stop gamifying activities that should be intrinsically motivating
- [ ] Preserve rewards only for genuinely algorithmic, routine tasks

### Phase 3: Build Intrinsic Motivation

- [ ] Add at least one autonomy feature (choice, customization, flexibility)
- [ ] Add at least one mastery feature (progress tracking, adaptive difficulty, feedback)
- [ ] Add at least one purpose feature (impact visibility, mission connection, community)
- [ ] Ensure onboarding leads with purpose ("why"), not mechanics ("how")
- [ ] Design feedback systems that are immediate, specific, and growth-oriented

### Phase 4: Measure and Iterate

- [ ] Track engagement without extrinsic rewards (true intrinsic engagement)
- [ ] Monitor retention after removing/changing reward systems
- [ ] Survey for autonomy satisfaction ("Do you feel in control?")
- [ ] Survey for mastery satisfaction ("Are you getting better at something?")
- [ ] Survey for purpose connection ("Does this product connect to something you care about?")
- [ ] A/B test intrinsic vs. extrinsic versions of features


<!-- ============================================================ -->
<!-- FILE: references/autonomy.md -->

# Autonomy: The Desire to Direct Our Own Lives

Autonomy is the foundational pillar of intrinsic motivation. It is not independence or isolation -- it is the sense that you are acting with volition and choice, even within constraints. Research consistently shows that when people feel autonomous, they are more engaged, more productive, more creative, and healthier. This reference provides actionable frameworks for designing autonomy into products, teams, and organizations.

## The Four T's of Autonomy

Daniel Pink identifies four dimensions where autonomy matters. Organizations and products that support all four unlock the deepest engagement.

### Task Autonomy: What Do I Work On?

Control over what you spend your time and energy on.

| Implementation | Description | Real-World Example |
|---------------|-------------|-------------------|
| 20% time | Dedicate a portion of work to self-directed projects | Google (Gmail, AdSense, Google News emerged from 20% time) |
| ShipIt days | 24-hour hack events where employees choose their projects | Atlassian's ShipIt (formerly FedEx days) |
| Choice boards | Let users/employees pick from a menu of tasks | Basecamp's "choose your own project" for non-core work |
| Self-selected goals | Individuals propose their own OKRs | W.L. Gore & Associates: "commitments" chosen by employees |

### Time Autonomy: When Do I Work?

Control over scheduling, pacing, and rhythm.

| Implementation | Description | Real-World Example |
|---------------|-------------|-------------------|
| ROWE | Results-Only Work Environment -- no required hours | Best Buy corporate (before reversal); many remote-first startups |
| Flexible core hours | Required overlap window, flexible otherwise | Buffer: 4-hour overlap, rest is flexible |
| No-meeting days | Protected blocks for deep work | Shopify's "no meeting Wednesdays" |
| Self-paced deadlines | User chooses their own timeline | Coursera: set your own course schedule |

### Technique Autonomy: How Do I Do It?

Control over methods, tools, and approaches.

| Implementation | Description | Real-World Example |
|---------------|-------------|-------------------|
| Tool freedom | Choose your own IDE, OS, software stack | GitHub: developers choose their own tools |
| Method freedom | Multiple valid approaches to the same goal | Spotify squads: each team picks its own engineering practices |
| Process flexibility | Adapt workflow to individual style | Valve: flat hierarchy, no prescribed process |
| Personalization | Users customize how they interact with a product | Notion: build any workflow you want |

### Team Autonomy: Who Do I Work With?

Control over collaborators, mentors, and group composition.

| Implementation | Description | Real-World Example |
|---------------|-------------|-------------------|
| Self-forming teams | People choose their project teams | Valve's "desks on wheels" -- move to any project |
| Mentor selection | Choose your own mentor or coach | Deloitte's self-selected mentorship program |
| Collaboration choice | Opt into working groups | Open-source communities: contribute to any project |
| Peer hiring | Team members interview and approve new members | Whole Foods: teams vote on new hires after trial period |

## Autonomy in Product Design

### Autonomy Enablers

Design patterns that increase user autonomy and intrinsic motivation.

| Pattern | How It Works | Example |
|---------|-------------|---------|
| **Progressive disclosure** | Show basics first, let users unlock complexity | Figma: simple tools visible, advanced features discoverable |
| **Customizable dashboards** | Users arrange their own information architecture | Jira: custom boards, filters, and views |
| **Opt-in features** | Features are available but never forced | Slack: optional app integrations, notification settings |
| **Multiple paths** | More than one way to achieve the same goal | Adobe Photoshop: keyboard shortcuts, menus, toolbar, search |
| **User-created workflows** | Users build their own automations | Zapier, IFTTT: user-defined triggers and actions |
| **Preference controls** | Granular settings for experience customization | YouTube: playback speed, caption preferences, theme |
| **Skip/dismiss options** | Users can bypass content they don't need | Most apps: "Skip tutorial" or "Remind me later" |
| **Undo/reversibility** | Decisions feel safe because they can be reversed | Gmail: "Undo send" eliminates fear of commitment |

### Autonomy Killers

Design patterns that strip user autonomy and reduce motivation.

| Anti-Pattern | Why It Hurts | Better Alternative |
|-------------|-------------|-------------------|
| **Forced tutorials** | "You must do this before proceeding" | Optional tutorials with skip option |
| **Mandatory notifications** | User has no control over interruptions | Granular notification preferences, DND mode |
| **Linear-only flows** | Only one path through the experience | Branching paths, choose-your-own-order |
| **No customization** | One-size-fits-all experience | Themes, layouts, feature toggles |
| **Irreversible actions** | Fear of making mistakes reduces exploration | Undo, version history, drafts |
| **Forced social sharing** | "Share to continue" or required profiles | Optional sharing, anonymous modes |
| **Dark patterns** | Tricking users into choices they didn't intend | Clear options with honest framing |
| **Auto-play/auto-scroll** | Content consumption without consent | Play/scroll initiated by user action |

## Autonomy in Team Management

### Results-Only Work Environment (ROWE)

Developed by Cali Ressler and Jody Thompson at Best Buy headquarters.

**Core principle:** Employees are evaluated solely on results, not on when or where they work.

**ROWE rules:**
1. Every meeting is optional
2. There are no required schedules
3. Nobody is judged on how many hours they work
4. Work happens anywhere, anytime
5. The only thing that matters is results

**Results at Best Buy:** Productivity increased 35%. Voluntary turnover dropped 90% in participating departments. Employee satisfaction scores increased significantly.

**Why it eventually ended:** New CEO Hubert Joly reversed ROWE in 2013, favoring in-office collaboration. The reversal itself demonstrated a key tension: autonomy requires sustained organizational commitment.

### 20% Time and FedEx Days

**Google's 20% time:** Engineers could spend one day per week on self-directed projects. Products that emerged: Gmail, Google News, AdSense, Google Suggest. Not all employees used it (some were too busy with core work), but its existence signaled trust and autonomy.

**Atlassian's ShipIt (FedEx Days):** Quarterly 24-hour sprints where employees work on anything they want, provided they "deliver" something by the next day (like FedEx). Results are presented to the entire company. Many ShipIt projects have become actual Atlassian features.

### Autonomy-Supportive Management Behaviors

| Behavior | Description |
|----------|-------------|
| Explain the "why" | Give context for decisions and constraints |
| Acknowledge feelings | Recognize that tasks may not be enjoyable |
| Offer choice within constraints | "Here's the goal -- how you get there is your call" |
| Minimize controlling language | Avoid "must," "should," "have to" when possible |
| Ask questions before giving answers | "What do you think?" before prescribing solutions |
| Set boundaries, not micromanagement | Define the sandbox, not every action within it |

## Case Studies

### Atlassian ShipIt

**Context:** Australian software company wanted to foster innovation without top-down mandates.

**Implementation:** Quarterly 24-hour "ShipIt" events (originally called FedEx Days). Employees form ad-hoc teams, work on anything they choose, and present results the next day. The company provides food, beverages, and celebration.

**Results:**
- Dozens of features shipped to customers originated from ShipIt projects
- Employee engagement scores consistently high
- Recruitment advantage: candidates cite ShipIt as a reason they want to work at Atlassian
- Cultural signal: "We trust you to know what's worth building"

### Best Buy ROWE

**Context:** Best Buy corporate headquarters experienced high turnover and low morale despite competitive compensation.

**Implementation:** Gradual department-by-department rollout of ROWE. No required hours, no required presence, purely results-based evaluation.

**Results:**
- 35% productivity increase in ROWE departments
- 90% reduction in voluntary turnover
- Employees reported higher satisfaction, less stress, better work-life balance
- Demonstrated that autonomy, not perks, drives retention

### Zappos Holacracy

**Context:** Online shoe retailer wanted to eliminate bureaucracy and empower employees.

**Implementation:** Adopted holacracy (self-management framework) in 2013. No traditional managers. Employees organized into self-governing "circles."

**Results (mixed):**
- Initial excitement about self-direction
- 14% of employees left during the transition (offered buyouts)
- Some teams thrived; others struggled without clear guidance
- Lesson: autonomy requires support structures, not just removal of hierarchy

## Balancing Autonomy with Alignment

Autonomy without direction is chaos. The goal is **aligned autonomy**: people have freedom in how they work, but clarity on what matters.

### The Alignment Framework

| Element | Leader Provides | Individual Chooses |
|---------|----------------|-------------------|
| **Vision** | Where we're going | How to contribute |
| **Goals** | What success looks like | How to achieve it |
| **Values** | Behavioral guardrails | Daily decisions |
| **Resources** | Budget, tools, access | How to deploy them |
| **Feedback** | Performance signals | How to respond and adjust |

### Guardrails That Enable Autonomy

- **Clear objectives:** People need to know what "done" looks like
- **Transparent constraints:** Budget limits, deadlines, and non-negotiables stated upfront
- **Accessible information:** Autonomy requires context; hoard information and autonomy fails
- **Psychological safety:** Freedom to fail without punishment
- **Regular check-ins:** Short, non-controlling syncs that provide context and remove blockers

## Autonomy Audit Checklist for Products

Use this checklist to evaluate whether your product supports user autonomy.

### User Control

- [ ] Users can skip onboarding or tutorials
- [ ] Users can choose the order of tasks or content
- [ ] Users can customize the interface (themes, layout, density)
- [ ] Users have granular notification controls (type, frequency, channel)
- [ ] Users can undo or reverse significant actions
- [ ] Users can export their data
- [ ] Users can delete their account and data

### Flexibility

- [ ] Multiple paths exist for completing core tasks
- [ ] Advanced features are available but not forced on beginners
- [ ] Users can set their own goals or targets
- [ ] The product adapts to individual workflows (or allows manual adaptation)
- [ ] Users can integrate with tools of their choice

### Absence of Coercion

- [ ] No forced social sharing or public profile requirements
- [ ] No dark patterns or manipulative consent flows
- [ ] No mandatory features that cannot be disabled
- [ ] No punitive mechanics for non-engagement (e.g., losing progress for inactivity)
- [ ] No artificial urgency that pressures decisions

## Autonomy Audit Checklist for Teams and Organizations

### Task Autonomy

- [ ] Team members have input on what projects they work on
- [ ] There is dedicated time for self-directed work (20% time, hack days)
- [ ] Individuals can propose new initiatives
- [ ] People can say "no" to projects without career penalty

### Time Autonomy

- [ ] Flexible work hours exist (or ROWE principles apply)
- [ ] There are protected blocks for deep work (no-meeting days or hours)
- [ ] People choose when to take breaks and vacation
- [ ] Deadlines are negotiated, not dictated, when possible

### Technique Autonomy

- [ ] Team members choose their own tools and methods
- [ ] Multiple approaches to the same problem are encouraged
- [ ] Process exists to serve the team, not to control it
- [ ] "How" decisions are made by the person closest to the work

### Team Autonomy

- [ ] People have input on who they collaborate with
- [ ] Cross-functional teams form organically around problems
- [ ] New hires meet the team before a final offer is extended
- [ ] Mentorship and coaching relationships are self-selected

### Cultural Indicators

- [ ] Managers explain "why" behind decisions routinely
- [ ] Controlling language ("must," "should") is rare in leadership communication
- [ ] Mistakes are treated as learning opportunities, not punishable offenses
- [ ] Information flows freely (no hoarding of context by managers)
- [ ] Trust is the default; surveillance and tracking are minimal


<!-- ============================================================ -->
<!-- FILE: references/case-studies.md -->

# Case Studies: Motivation Science in Practice

Six real-world cases where motivation science -- applied or violated -- produced measurable outcomes. Each follows the same structure: context, motivation challenge, AMP application (or failure), results, and transferable lessons. The final section identifies cross-cutting patterns and common failure modes.

## Case Study 1: Atlassian ShipIt Days (Autonomy)

**Organization:** Atlassian, Australian enterprise software company (Jira, Confluence, Trello, Bitbucket). Founded 2002. Over 10,000 employees.

**Motivation Challenge:** Atlassian wanted to foster innovation without top-down mandates or innovation committees. Traditional hackathons at other companies felt forced, had narrow scopes defined by management, and produced ideas that never shipped.

**AMP Application -- Primary lever: Autonomy (Task)**

Atlassian created "ShipIt" (originally called FedEx Days because you had to "deliver" overnight).

| Element | Design Choice | AMP Principle |
|---------|--------------|---------------|
| Project selection | Employees choose anything they want to build | Task autonomy |
| Team formation | Self-selected teams, any combination of roles | Team autonomy |
| Timeline | 24 hours, start Thursday afternoon, present Friday | Time constraint creates flow conditions |
| Presentation | All projects demoed to entire company | Purpose (sharing with community) |
| Judging | Peer voting, not management selection | Autonomy (community decides) |
| Implementation | Winning projects often get development time | Mastery (see your idea become real) |
| Frequency | Quarterly | Regular enough to sustain engagement |

**What Atlassian did NOT do:** No cash prizes. No restriction to business priorities. No manager approval required. No mandatory participation.

**Results:** Dozens of customer-facing features originated from ShipIt. Employee engagement consistently high, with ShipIt cited as a top cultural element. Candidates mention ShipIt as a reason they want to join. Serves as a low-cost R&D pipeline with zero bureaucracy.

**Lessons:**
1. **Autonomy without prizes works.** Intrinsic satisfaction of building, presenting, and potentially shipping is more motivating than cash.
2. **Constraints enable creativity.** The 24-hour limit created urgency and flow conditions.
3. **Regularity matters.** Quarterly events build cultural expectation without losing novelty.
4. **Peer judgment > management judgment.** Community voting creates shared ownership.

## Case Study 2: 3M's 15% Time (Autonomy to Mastery)

**Organization:** 3M (Minnesota Mining and Manufacturing). Global science and manufacturing company. Over 90,000 employees. Founded 1902.

**Motivation Challenge:** 3M needed continuous new product innovations. Their business model required that 30% of revenue come from products introduced in the last four years. Traditional R&D management was too slow and too narrow.

**AMP Application -- Primary lever: Autonomy (Task + Technique)**

Starting in the 1950s, 3M let technical employees spend 15% of work time on self-chosen projects.

| Element | Design Choice | AMP Principle |
|---------|--------------|---------------|
| Time allocation | 15% of work hours for self-directed exploration | Time and task autonomy |
| Approval required | None for exploration phase | Technique autonomy |
| Funding | Small grants through informal channels | Removes barriers to experimentation |
| Failure tolerance | "Thou shalt not kill ideas" as cultural principle | Mastery mindset (failure = learning) |
| Knowledge sharing | Internal technical forums, cross-divisional sharing | Purpose (advancing collective knowledge) |

**Results:** Post-it Notes emerged from Spencer Silver's "failed" adhesive combined with Art Fry's 15% project -- now a multi-billion dollar product line. Numerous medical and industrial innovations came from self-directed exploration. 3M sustained 30%+ revenue from new products for decades.

**Lessons:**
1. **Autonomy produces serendipity.** Directed R&D would never have assigned "invent a weak adhesive."
2. **Time autonomy requires organizational patience.** 15% time produces results in years, not quarters.
3. **Cross-pollination needs autonomy.** Silver's adhesive only became Post-it Notes because Fry had freedom to explore an unrelated application.
4. **Cultural norms matter more than formal policies.** The policy only works because 3M genuinely tolerates failure.

## Case Study 3: Duolingo (Mastery + Purpose, with Extrinsic Tension)

**Organization:** Duolingo, language learning platform. Founded 2011. Over 500 million registered users.

**Motivation Challenge:** Language learning has one of the highest dropout rates of any self-improvement activity. Most people quit within weeks. Duolingo needed daily engagement for months or years.

**AMP Application -- Primary levers: Mastery + Purpose**

| Element | Design Choice | AMP Principle |
|---------|--------------|---------------|
| Adaptive difficulty | AI adjusts question difficulty based on performance | Mastery (flow channel maintenance) |
| Skill tree | Visual map of language competencies | Mastery (progress visibility) |
| Immediate feedback | Instant correction with explanation | Mastery (deliberate practice) |
| Course choice | Users choose language and topics | Autonomy (task) |
| Mission framing | "Free language education for the world" | Purpose (democratization) |
| Stories feature | Narrative-based learning with cultural context | Purpose (human connection) |

**The extrinsic tension:** Duolingo also uses streaks (can become anxiety-driven), leaderboards (discourages non-competitive users), gems/lingots (extrinsic currency), and streak freezes (monetizes the anxiety the streak created).

**Results:** 500M+ registered users, 30M+ daily active users, higher retention than most educational apps. Research shows effectiveness for basic proficiency. Over $500M annual revenue.

**Lessons:**
1. **Mastery design is the core engine.** Adaptive difficulty and immediate feedback keep learning effective.
2. **Streaks are a double-edged sword.** They drive daily habits but risk shifting motivation from "I want to learn" to "I can't break my streak."
3. **Extrinsic and intrinsic can coexist, carefully.** Success comes from a strong intrinsic core wrapped with extrinsic elements. The risk is the extrinsic layer overwhelming the intrinsic core.

## Case Study 4: Best Buy ROWE (Autonomy)

**Organization:** Best Buy, American consumer electronics retailer. Corporate headquarters in Richfield, Minnesota.

**Motivation Challenge:** High turnover, low morale, and presenteeism (employees physically present but disengaged) despite competitive compensation.

**AMP Application -- Primary lever: Autonomy (Time + Technique)**

Cali Ressler and Jody Thompson developed ROWE (Results-Only Work Environment) and piloted it at Best Buy headquarters starting in 2003.

| ROWE Principle | Traditional Approach | ROWE Approach |
|---------------|---------------------|---------------|
| Work hours | 9-5, Monday-Friday | Work whenever you want |
| Work location | At your desk | Work wherever you want |
| Meetings | Mandatory attendance | Every meeting is optional |
| Vacation | Request and approval needed | Take time off when you want |
| Measurement | Hours worked, face time | Results delivered |

**Results:** Productivity increased 35% across participating departments. Voluntary turnover dropped 90%. Employee satisfaction increased significantly. Reduced stress and fewer sick days. In 2013, new CEO Hubert Joly reversed ROWE, requiring return to office.

**Lessons:**
1. **Autonomy produces measurable results.** 35% productivity increase and 90% turnover reduction are among the most compelling data points for workplace autonomy.
2. **ROWE requires cultural commitment.** When leadership changed, the program was reversed. Autonomy initiatives depending on a single champion are fragile.
3. **Results measurement must precede autonomy.** ROWE only works when "results" are clearly defined. Departments with ambiguous outputs struggled.
4. **Taking away autonomy is worse than never granting it.** Employees who experienced ROWE and lost it reported higher dissatisfaction than those who never had it.

## Case Study 5: Wikipedia (Purpose-Driven Contribution)

**Organization:** Wikipedia, free online encyclopedia. Founded 2001. Over 60 million articles in 300+ languages. Entirely community-written and edited.

**Motivation Challenge:** Create and maintain the largest encyclopedia in history using entirely unpaid volunteer labor. No salary, no equity, no commissions.

**AMP Application -- Primary lever: Purpose, supported by Autonomy and Mastery**

| Element | Design Choice | AMP Principle |
|---------|--------------|---------------|
| Mission | "Free access to the sum of all human knowledge" | Purpose (profound and specific) |
| Contribution model | Anyone can edit any article | Autonomy (total task/technique freedom) |
| Recognition | Edit history, contribution page, barnstars | Mastery (visible growth) |
| Governance | Community-developed policies, elected administrators | Autonomy (self-governance) |
| Revenue model | Donations only, no advertising | Purpose (mission integrity) |

**Results:** 60M+ articles across 300+ languages. ~300,000 monthly active editors. Accuracy rivaling traditional encyclopedias. Top-10 global website. 20+ years of operation on ~$170M annual budget.

**Lessons:**
1. **Purpose can replace payment entirely.** Hundreds of thousands contribute billions of hours because they believe in the mission.
2. **Autonomy is the mechanism.** Anyone can edit anything -- no gatekeeper, no approval process.
3. **Mission integrity matters.** Refusing advertising maintains credibility and editor trust. Ads would erode volunteer motivation.
4. **Scale requires governance, not management.** Community-developed policies provide alignment without hierarchy.

## Case Study 6: The Motivation Destroyer -- A Cautionary Tale

**Organization:** Composite case based on documented patterns at multiple organizations (Sears, Yahoo, Microsoft under stack-ranking) that implemented aggressive performance-based incentives.

**What They Did (Motivation 2.0 Playbook):**
- Stack-ranked engineers (bottom 10% on performance improvement plans)
- Set escalating quarterly sales targets with escalating bonuses
- Required cross-team collaboration metrics for bonus eligibility
- Displayed real-time individual performance leaderboards
- Tied up to 40% of compensation to individual metrics

**What Actually Happened:**

| Initiative | Actual Outcome | AMP Violation |
|-----------|---------------|---------------|
| Stack ranking | Engineers avoided hard projects, hoarded knowledge | Killed mastery pursuit |
| Quarterly targets | Sales front-loaded easy deals, gamed timing | Short-term thinking (Flaw 7) |
| Forced collaboration | Fake cross-team meetings, checkbox compliance | Killed autonomy, encouraged cheating |
| Leaderboards | Top performers territorial; bottom demoralized | Crushed intrinsic motivation |
| Performance bonuses | Optimized measurable metrics, ignored unmeasured work | Narrowed focus (Flaw 2) |

**The cascade:** Aggressive incentives led to metric gaming, which led to more metrics, which led to more gaming and less trust, which led to surveillance, which collapsed autonomy, which killed intrinsic motivation. Only extrinsic motivation remained, requiring bigger incentives. The cycle repeated until talent left.

**Results:** Short-term revenue briefly increased. Innovation declined significantly. Collaboration decreased despite metrics. Voluntary turnover among top performers rose 25%+. Long-term revenue declined.

**Lessons:**
1. **Incentives that measure everything motivate nothing.** People optimize the measurement system, not the actual work.
2. **Stack ranking destroys collaboration.** Microsoft famously abandoned it in 2013 after years of internal damage.
3. **The best people leave first.** Top performers have the most options and the lowest tolerance for controlling environments.
4. **Recovery is slow.** Once intrinsic motivation culture is destroyed, rebuilding takes years.

## Cross-Cutting Patterns

### What Separates Intrinsic from Extrinsic Motivation Design

| Dimension | Extrinsic Design | Intrinsic Design |
|-----------|-----------------|-----------------|
| **Starting question** | "How do we get people to do X?" | "How do we create conditions where people want to do X?" |
| **Control locus** | Organization controls behavior | Individual controls behavior; organization provides context |
| **Feedback purpose** | Judgment and ranking | Growth and improvement |
| **Failure treatment** | Punishment or consequence | Learning opportunity |
| **Time horizon** | Quarterly or shorter | Years or longer |
| **Sustainability** | Requires escalation | Self-renewing through growth |

### Common Motivation Design Failures

| Failure | Root Cause | Prevention |
|---------|-----------|------------|
| Gamification that doesn't engage | Extrinsic mechanics on uninteresting core | Fix the core experience first |
| Innovation programs producing nothing | Too many controls and approval gates | Give genuine autonomy; accept most experiments fail |
| Engagement spikes then crashes | Extrinsic triggers that don't build habit | Build intrinsic value first |
| Retention efforts that fail | Trying to retain with money, not meaning | Ensure AMP is present |
| Culture initiatives that feel hollow | Values don't match policies | Align actions with words |

### The AMP Test: Five Questions for Any Motivation System

| Question | Healthy Answer | Unhealthy Answer |
|----------|---------------|------------------|
| Would people do this without the reward? | "Yes, many would" | "No, the reward is the only reason" |
| Does the system trust people by default? | "Yes, we assume good intent" | "No, we monitor and verify" |
| Can individuals shape their experience? | "Yes, there's meaningful choice" | "No, the path is predetermined" |
| Is failure treated as learning? | "Yes, we analyze and adjust" | "No, failure has consequences" |
| Can people articulate why it matters? | "Yes, they connect to the mission" | "No, they just know the metrics" |


<!-- ============================================================ -->
<!-- FILE: references/extrinsic-rewards.md -->

# The Seven Deadly Flaws of Extrinsic Rewards

Extrinsic rewards -- bonuses, prizes, commissions, points, badges -- are the default tool organizations reach for when they want to change behavior. The research is clear: for any work requiring cognitive effort, creativity, or judgment, extrinsic "if-then" rewards either fail to improve performance or actively make it worse. This reference provides a deep dive into the seven mechanisms by which rewards backfire, when they do work, and how to design reward systems that minimize damage.

## Flaw 1: Extinguish Intrinsic Motivation

When people already find a task interesting, adding an external reward reduces their desire to do it once the reward disappears.

### The Research

**Deci (1969):** College students solved Soma puzzles. Group A was paid in session two; Group B was never paid. In session three (no payment for either), Group A spent significantly less free time on the puzzles. Payment had turned play into work.

**Lepper, Greene, & Nisbel (1973):** Preschoolers who already liked drawing were divided into three groups. The "expected reward" group was told they'd get a certificate for drawing. Two weeks later, these children drew 50% less than children who received no reward or an unexpected reward. The expected reward had undermined what was previously spontaneous enjoyment.

**Meta-analysis by Deci, Koestner, & Ryan (1999):** Reviewed 128 studies and found that tangible, expected, contingent rewards significantly undermine intrinsic motivation for interesting tasks. The effect is robust across ages, settings, and cultures.

### Mechanism

The cognitive shift is called the **overjustification effect**. When an external reason is added to an activity that already has an internal reason, the brain recategorizes the activity: "I must be doing this for the reward, not because I enjoy it." Remove the reward and the internal reason has been weakened.

### Product Implications

| Scenario | What Happens | Example |
|----------|-------------|---------|
| Paying users to write reviews | Users stop writing reviews without payment | Early Amazon Vine program churn |
| Points for every login | Users login for points, not value | Engagement drops when points system changes |
| Bonuses for feature usage | Feature becomes "work" | Enterprise software with mandatory adoption bonuses |

## Flaw 2: Diminish Performance

External rewards narrow focus, which helps for simple tasks but hurts for tasks requiring creative problem-solving.

### The Candle Problem (Glucksberg, 1962)

Participants were given a candle, a box of thumbtacks, and matches. The goal: attach the candle to the wall so wax doesn't drip on the table. The solution requires creative insight -- empty the box, tack it to the wall, place the candle inside.

- **Group offered cash rewards** for fast solving: took **3.5 minutes longer** on average
- Rewards narrowed their focus; they couldn't see the box as anything other than a container for tacks
- When the tacks were presented **outside** the box (making the solution obvious/algorithmic), the rewarded group solved faster

This is the core finding: rewards help with algorithmic tasks (clear path to solution) and hurt with heuristic tasks (requiring exploration and insight).

### The London School of Economics Review (2009)

An analysis of 51 studies of corporate pay-for-performance plans found that "financial incentives can result in a negative impact on overall performance." The pattern held across industries and compensation structures.

### Product Implications

- Reward systems that create urgency (countdown timers, limited-time bonuses) narrow user focus and reduce exploration
- Competition-based features (leaderboards with prizes) reduce the creative solutions users discover
- Gamification that rewards speed over quality drives shallow engagement

## Flaw 3: Crush Creativity

Rewards constrain the mental space needed for creative work by directing attention toward the reward and away from open exploration.

### The Research

**Amabile (1985):** Artists who created commissioned (rewarded) work were rated by expert panels as significantly less creative than when the same artists created non-commissioned work. The quality of execution was equivalent; only creativity suffered.

**McGraw & McCullers (1979):** Participants rewarded for solving problems continued to use rote strategies even after the problems changed and required new approaches. The reward locked them into existing patterns.

### Why This Matters for Product Design

- Feature bounties and hackathon prizes can reduce the creativity of submissions
- "Fastest to complete" challenges in learning products discourage experimentation
- Reward-driven A/B testing (rewarding teams for wins) can reduce willingness to run bold experiments

## Flaw 4: Crowd Out Good Behavior

When you attach a financial value to a behavior that was previously governed by social or moral norms, people shift from a social framework to a market framework.

### The Daycare Study (Gneezy & Rustichelli, 2000)

A daycare in Haifa, Israel, introduced a fine for parents who picked up children late. The result: **late pickups doubled**. Parents reframed lateness from a moral failing ("I'm inconveniencing the teacher") to a market transaction ("I'm paying for extra time"). When the fine was later removed, late pickups stayed high -- the social norm had been permanently damaged.

### The Blood Donation Effect (Titmuss, 1970; Mellstrom & Johannesson, 2008)

When blood donors were offered small payments, donation rates dropped -- especially among women. Payment crowded out the altruistic motivation. The act shifted from "generous contribution" to "low-paying job."

### Product Implications

| Good Behavior | Reward Introduced | Result |
|--------------|-------------------|--------|
| Community help (forums) | Points per answer | Quantity up, quality down; helpful users leave |
| User referrals (organic) | Cash per referral | Spam referrals replace genuine recommendations |
| Content creation (passion) | Pay per post | Clickbait replaces thoughtful content |

## Flaw 5: Encourage Cheating, Shortcuts, and Unethical Behavior

When rewards are tied to specific outcomes, people optimize for the metric -- even through dishonest means.

### Case Studies

**Wells Fargo (2016):** Employees were given aggressive sales targets with bonuses. They responded by opening over 3.5 million fake accounts without customer consent. The reward system didn't create bad people; it created an environment where good people did bad things.

**Sears Auto Centers (1992):** Mechanics were given minimum repair quotas. They began recommending unnecessary repairs. California's Department of Consumer Affairs found systematic overcharging driven entirely by the incentive structure.

**Atlanta Public Schools (2009):** Teachers and administrators altered standardized test scores after bonuses were tied to test performance. 178 educators were implicated. The reward system made cheating the rational economic choice.

### The Pattern

```
Specific metric target + Reward for hitting it = Optimized metric (by any means)
```

### Product Implications

- Rewarding users for "completing" profiles leads to fake data entry
- Paying for app reviews leads to fake reviews
- Rewarding content volume leads to AI-generated spam
- Referral bonuses lead to self-referral fraud

## Flaw 6: Become Addictive

Extrinsic rewards follow the same habituation curve as other stimuli: the same reward produces diminishing satisfaction over time, requiring escalation.

### The Hedonic Treadmill in Compensation

Last year's bonus becomes this year's expectation. Research by Kahneman and Deaton (2010) showed that while emotional well-being rises with income up to approximately $75,000/year (adjusted for inflation), it plateaus beyond that. Yet bonus expectations continue to escalate.

### The Escalation Pattern

| Year | Bonus | Satisfaction | Expectation for Next Year |
|------|-------|-------------|--------------------------|
| 1 | $5,000 | High | $5,000+ |
| 2 | $5,000 | Neutral | $7,000+ |
| 3 | $5,000 | Negative | $10,000+ |
| 4 | $7,000 | Moderate | $10,000+ |

The same dynamic applies in products: a daily login reward that excited users in month one becomes an expectation by month three and a grievance if removed by month six.

### Product Implications

- Points systems require inflation management (users expect more points over time)
- Discount-based engagement (coupons, sales) trains users to wait for deals
- Streak rewards lose motivational power and become anxiety-driven obligations

## Flaw 7: Foster Short-Term Thinking

Rewards orient behavior toward the reward period and away from long-term value creation.

### The Research

**Laverty (1996):** Quarterly earnings incentives drive executives to sacrifice long-term R&D for short-term results. Companies with heavy short-term incentives invest less in innovation, employee development, and infrastructure.

**Thaler et al. (1997):** People given frequent performance feedback (analogous to frequent reward cycles) take fewer risks and make worse long-term decisions than those given infrequent feedback. This is called **myopic loss aversion**.

### Product Implications

| Short-Term Incentive | Short-Term Behavior | Long-Term Cost |
|---------------------|---------------------|----------------|
| Daily login rewards | Users login but don't engage | No habit formation; users leave when rewards stop |
| Flash sale urgency | Users buy impulsively | Increased returns; reduced brand trust |
| Monthly usage targets | Users binge at month-end | No sustainable workflow adoption |

## When Extrinsic Rewards DO Work

Rewards are not universally harmful. They work well for **algorithmic tasks** -- tasks with a clear set of steps and a known solution.

### Algorithmic vs. Heuristic Tasks

| Task Type | Description | Reward Effect | Examples |
|-----------|-------------|---------------|----------|
| **Algorithmic** | Clear steps, known solution | Rewards improve speed and output | Data entry, assembly, form filling |
| **Heuristic** | No clear path, requires exploration | Rewards hurt performance | Design, strategy, writing, coding |

### Conditions Where Rewards Help

- The task is genuinely boring and has no intrinsic motivation
- The task requires no creative thinking
- The reward acknowledges that the task is dull ("I know this isn't exciting, but...")
- There is no existing intrinsic motivation to undermine

## "If-Then" vs. "Now-That" Rewards

This distinction is the most actionable takeaway for reward design.

### Comparison

| Dimension | "If-Then" Reward | "Now-That" Reward |
|-----------|-----------------|-------------------|
| **Timing** | Announced before the task | Given after the task |
| **Expectation** | Expected, contingent | Unexpected, non-contingent |
| **Framing** | "If you do X, you get Y" | "Now that you did X, here's Y" |
| **Motivation impact** | Undermines intrinsic motivation | Minimal impact on intrinsic motivation |
| **Example (product)** | "Complete 5 lessons to earn a badge" | "You completed 5 lessons! Here's something special." |
| **Example (team)** | "Hit quota, get bonus" | "Your work this quarter was outstanding -- here's a bonus" |

### Why "Now-That" Works Better

- No prior expectation means no cognitive reframing of the task
- The reward feels like recognition, not payment
- The person doesn't optimize for the reward during the task
- Caution: if "now-that" rewards become predictable, they convert to "if-then" rewards

## Reward Design Guidelines

When rewards are genuinely necessary, follow these principles to minimize damage.

### Checklist for Necessary Reward Systems

- [ ] The task is primarily algorithmic (clear steps, little creativity required)
- [ ] There is minimal existing intrinsic motivation to undermine
- [ ] The reward acknowledges the routine nature of the task
- [ ] The reward is offered with maximum autonomy in how to complete the task
- [ ] The reward is non-controlling (no surveillance or micromanagement attached)
- [ ] The reward provides useful information about competence (feedback, not just payment)
- [ ] The reward is fair relative to the effort (unfair rewards are worse than no reward)
- [ ] "Now-that" is preferred over "if-then" wherever possible
- [ ] The reward doesn't create a single metric that invites gaming

### Reward Escalation Prevention

| Strategy | How It Works |
|----------|-------------|
| Vary reward type | Alternate between recognition, autonomy grants, learning opportunities |
| Keep rewards unexpected | Surprise recognition prevents entitlement cycles |
| Tie rewards to effort, not outcome | "You worked hard on this" vs. "You hit the number" |
| Use non-tangible rewards | Autonomy, choice, praise, and feedback resist habituation |
| Cap reward frequency | Monthly or quarterly instead of daily prevents rapid escalation |

## Common Reward System Mistakes in Products and Teams

### Product Mistakes

| Mistake | Why It Fails | Better Approach |
|---------|-------------|-----------------|
| Points for every action | Devalues meaningful progress | Reserve recognition for genuine milestones |
| Leaderboards showing top 10 | Discourages 99% of users | Show personal progress or nearby peers |
| Time-limited rewards | Creates anxiety, not engagement | Celebrate completion regardless of timing |
| Removing earned rewards | Feels punishing, erodes trust | Rewards once earned should persist |
| Identical rewards for all | No autonomy, no personal meaning | Let users choose their reward type |

### Team Mistakes

| Mistake | Why It Fails | Better Approach |
|---------|-------------|-----------------|
| Stack-ranking with bonuses | Pits team members against each other | Team-based recognition |
| Individual commissions only | Discourages collaboration | Mix individual and team incentives |
| Surprise metric changes | Destroys trust in the system | Stable, transparent criteria |
| Paying for hours, not output | Rewards presence over productivity | Focus on outcomes and autonomy |
| Annual reviews tied to ratings | Once-a-year feedback cycle | Continuous, informal feedback |

### Self-Assessment: Is Your Reward System Helping or Hurting?

| Question | Yes = Risk | Action |
|----------|-----------|--------|
| Do users/employees work only when rewarded? | Intrinsic motivation is gone | Rebuild intrinsic drivers before adding rewards |
| Are people gaming the metrics? | Reward is misaligned | Redesign metrics or remove contingent rewards |
| Do people expect bigger rewards each cycle? | Addiction pattern | Shift to non-tangible, variable recognition |
| Did engagement drop after changing rewards? | Reward dependency | Gradually transition to intrinsic motivation design |
| Are people doing the minimum to qualify? | No intrinsic interest | The task may need redesign, not better rewards |


<!-- ============================================================ -->
<!-- FILE: references/mastery.md -->

# Mastery: The Desire to Get Better at Something That Matters

Mastery -- the urge to improve, to develop skill, to feel competent -- is one of the most powerful forces in human motivation. Unlike extrinsic rewards that diminish over time, the pursuit of mastery is self-renewing: the better you get, the more you want to get better. This reference provides a deep dive into the three laws of mastery, the science of flow states, deliberate practice principles, and actionable patterns for designing mastery into products and teams.

## Three Laws of Mastery

### Law 1: Mastery Is a Mindset

Mastery begins with how you think about ability itself. Carol Dweck's research at Stanford identifies two mindsets that determine whether people pursue mastery or avoid it.

| Dimension | Fixed Mindset | Growth Mindset |
|-----------|--------------|----------------|
| **Core belief** | Ability is innate and static | Ability is developed through effort |
| **Response to challenge** | Avoidance (might reveal inadequacy) | Embrace (opportunity to grow) |
| **Response to failure** | Devastation, shame | Learning, adjustment |
| **Response to effort** | "If I have to try hard, I must not be good" | "Effort is the path to mastery" |
| **Response to criticism** | Defensive, dismissive | Reflective, integrative |
| **Response to others' success** | Threatened | Inspired |

**Key finding (Dweck, 2006):** Simply telling students that intelligence is malleable (growth mindset intervention) improved their performance significantly compared to a control group. The mindset shift preceded the behavioral change.

**Design implication:** Products and teams should frame every signal in growth terms.

| Fixed Mindset Signal | Growth Mindset Signal |
|---------------------|----------------------|
| "You failed" | "You haven't mastered this yet" |
| "Score: 60/100" | "You've improved 15 points since last week" |
| "Wrong answer" | "Try a different approach" |
| Performance ranking | Personal progress tracking |
| "You're a natural" | "Your practice is paying off" |

### Law 2: Mastery Is a Pain

Mastery requires sustained effort through what Anders Ericsson calls **deliberate practice** -- focused, structured, effortful work at the edge of current ability. It is not inherently enjoyable in the moment, but it produces a deep satisfaction that passive entertainment never can.

**The paradox:** The activities that lead to mastery often feel uncomfortable while you're doing them. The reward comes from looking back and seeing how far you've come.

**Deliberate practice principles (Ericsson & Pool, 2016):**

1. **Focused attention:** Full concentration on the specific skill being developed
2. **Just beyond current ability:** Practice in the zone where failure is frequent but not overwhelming
3. **Immediate feedback:** Know whether you succeeded or failed right away
4. **Repetition with variation:** Repeat the skill, but vary the conditions
5. **Expert guidance:** A coach or system that identifies specific weaknesses

**This is where flow states emerge.** When challenge and skill are balanced at the edge of ability, and feedback is immediate, people enter the optimal experience state that Csikszentmihalyi documented.

### Law 3: Mastery Is Asymptotic

You can approach mastery but never fully reach it. Like an asymptote in mathematics, you get closer and closer but never arrive.

**Why this matters:** If mastery were achievable, people would stop once they reached it. Because it's asymptotic, the pursuit itself becomes the source of satisfaction. There is always a next level, a refinement, a deeper understanding.

**Design implication:** Never create a "you've mastered everything" endpoint. Always reveal the next horizon.

| Anti-Pattern | Why It Fails | Better Design |
|-------------|-------------|---------------|
| "100% complete" with nothing beyond | User has nowhere to go | Reveal advanced challenges or new dimensions |
| Level cap with no endgame | Mastery pursuit ends abruptly | Prestige levels, new skill trees, community challenges |
| "Expert" badge as terminal state | Implies nothing left to learn | "Expert" unlocks mentor role or harder content |

## Flow State: Csikszentmihalyi's Conditions

Mihaly Csikszentmihalyi identified flow as the optimal psychological state where people are fully absorbed in an activity. It is the experiential manifestation of mastery pursuit.

### The Eight Conditions of Flow

| Condition | Description | Design Application |
|-----------|-------------|-------------------|
| **Clear goals** | Know exactly what you're trying to achieve | Explicit objectives for every task |
| **Immediate feedback** | Know instantly whether you're succeeding | Real-time signals (visual, auditory, haptic) |
| **Challenge-skill balance** | Task difficulty matches current ability | Adaptive difficulty systems |
| **Concentration** | Deep focus without interruption | Minimize notifications during active tasks |
| **Loss of self-consciousness** | Too absorbed to worry about judgment | Remove social comparison during focused work |
| **Sense of control** | Feel capable of influencing the outcome | User agency over the task |
| **Transformation of time** | Hours feel like minutes | Don't interrupt with unnecessary time markers |
| **Autotelic experience** | The activity is intrinsically rewarding | The doing is the reward |

### The Flow Channel

The relationship between challenge level and skill level determines the user's psychological state.

```
Challenge
Level
  High  |  ANXIETY      |  AROUSAL     |  FLOW
        |               |              |
  Med   |  WORRY        |  CONTROL     |  FLOW
        |               |              |
  Low   |  APATHY       |  BOREDOM     |  RELAXATION
        |_______________|______________|_______________
           Low             Medium          High
                        Skill Level
```

**The goal:** Keep users in the FLOW channel by progressively increasing challenge as skill grows. If a user is anxious, reduce difficulty. If bored, increase it.

### Flow Disruptors

Patterns that break flow state and should be avoided during focused activities.

| Disruptor | Example | Solution |
|-----------|---------|----------|
| Unexpected popups | "Rate this app!" during active use | Queue non-urgent prompts for natural break points |
| Social notifications | "Your friend just posted!" during work | DND mode during focused tasks |
| Ads or interruptions | Banner ads during gameplay or learning | Ad-free zones during flow activities |
| Forced waiting | Loading screens, cooldown timers | Preload content, eliminate artificial gates |
| Context switching | Navigating away for a sub-task | Keep all needed tools in-context |

## Deliberate Practice in Product Design

Products can structure experiences that mirror deliberate practice principles.

| Principle | Product Pattern | Example |
|-----------|----------------|---------|
| **Focused attention** | Single-task mode, distraction blocking | Forest app blocks phone use during focus sessions |
| **Edge of ability** | Adaptive difficulty that adjusts to performance | Duolingo adjusts question difficulty based on recent accuracy |
| **Immediate feedback** | Real-time response to user actions | Grammarly highlights errors as you type |
| **Repetition with variation** | Spaced repetition with varied context | Anki flashcards: same concept, different angles |
| **Expert guidance** | AI-powered coaching, curated feedback | GitHub Copilot suggests improvements in real-time |

## Mastery in Product Design

### Progress Systems That Work

Progress visibility is essential for mastery motivation. Users need to see where they've been, where they are, and where they're going.

| Pattern | Description | Example |
|---------|-------------|---------|
| **Skill trees** | Visual map of abilities and their relationships | Codecademy learning paths |
| **Progress bars** | Linear completion tracking | LinkedIn profile strength meter |
| **Contribution graphs** | Heat maps of activity over time | GitHub contribution graph |
| **Before/after comparisons** | Show the user's past self vs. present self | Language learning: compare day-1 recording to day-60 |
| **Milestone celebrations** | Mark significant achievements | Fitbit: vibration and animation at 10,000 steps |
| **Streak tracking** | Consecutive days of practice | Duolingo streaks (note: can shift to extrinsic if overemphasized) |

### Adaptive Difficulty Design

Matching challenge to skill is the single most important mastery design principle.

| User Signal | Interpretation | System Response |
|------------|---------------|-----------------|
| Completing tasks too quickly | Challenge too low | Increase difficulty, skip ahead |
| Completing tasks with high accuracy | Nearing mastery of current level | Introduce next-level content |
| Failing repeatedly | Challenge too high | Reduce difficulty, offer hints |
| Long pauses between actions | Confusion or frustration | Provide contextual help |
| Voluntary engagement with harder content | Seeking challenge | Unlock advanced options |

### Feedback Loop Design

Effective feedback for mastery has specific characteristics.

| Characteristic | Description | Anti-Pattern |
|---------------|-------------|-------------|
| **Immediate** | Happens within seconds of the action | Delayed reports (weekly summaries) |
| **Specific** | Tells you exactly what to adjust | Generic "good job" or "try again" |
| **Actionable** | Suggests a concrete next step | Vague advice ("be more creative") |
| **Non-judgmental** | Focuses on the work, not the person | "You're bad at this" |
| **Comparative to self** | Shows improvement over your own baseline | Comparison only to others |
| **Calibrated** | Level of detail matches user's experience | Expert-level feedback for beginners |

## Mastery in Teams

### Creating a Mastery Culture

| Practice | Description | Implementation |
|----------|-------------|---------------|
| **Stretch goals** | Assignments that push beyond current comfort zone | 70-20-10 rule: 70% current skill, 20% stretch, 10% brand new |
| **Learning budgets** | Dedicated money and time for skill development | $1,000-$5,000/year per person for courses, conferences, books |
| **Internal teaching** | Team members teach each other | Lunch-and-learn sessions, internal tech talks |
| **Failure reviews** | Analyze what went wrong without blame | Blameless post-mortems (Etsy, Google model) |
| **Skill mapping** | Visible competency matrices | Team skill radar charts, updated quarterly |
| **Mentorship programs** | Pair experienced practitioners with learners | Self-selected mentorship (not assigned) |

### Goldilocks Tasks

The most engaging tasks are "Goldilocks tasks" -- not too hard, not too easy.

**Framework for task assignment:**

```
Too Easy (Boredom)          Goldilocks Zone (Flow)          Too Hard (Anxiety)
|__________________________|_____________________________|________________________|
- Repetitive tasks         - Familiar with one new        - Multiple unknown
  below skill level          element                        variables
- No learning required     - Clear goal, uncertain path   - No relevant experience
- Already mastered         - Achievable with full effort  - No support available
- "I could do this in      - "I'll need to figure         - "I have no idea where
   my sleep"                  this out"                      to start"
```

**Manager's role:** Continuously adjust task difficulty as team members grow. What was a Goldilocks task six months ago may now be too easy.

## Progress Visualization Patterns

### Effective Progress Indicators

| Type | Best For | Example |
|------|----------|---------|
| **Linear progress bar** | Tasks with clear completion criteria | Course completion: 7 of 12 modules |
| **Radial/circular progress** | Recurring goals or habits | Activity rings (Apple Watch) |
| **Heat map** | Consistency tracking over time | GitHub contribution graph |
| **Skill radar chart** | Multi-dimensional skill development | RPG character stats applied to real skills |
| **Before/after timeline** | Showing improvement over time | Writing quality comparison: first draft vs. tenth |
| **Level indicators** | Gamified skill tiers | Stack Overflow reputation and badges |
| **Micro-progress signals** | Within-task feedback | Typing speed indicator during a lesson |

### Progress Visualization Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|-------------|-------------|-----|
| Progress only relative to others | Discourages most users | Show personal progress first |
| All-or-nothing completion | No credit for partial progress | Granular sub-task tracking |
| Hidden progress | Users can't see their growth | Make progress visible by default |
| Vanity metrics | Numbers that don't reflect real skill | Tie metrics to actual competence |
| Resetting progress | Losing accumulated achievement | Progress should only grow |

## Mastery Audit Checklist

### Progress Visibility

- [ ] Users can see their current skill level or progress
- [ ] Progress is tracked over time (not just current state)
- [ ] Milestones and achievements mark significant progress points
- [ ] Users can compare their current self to their past self
- [ ] Progress indicators are tied to meaningful skill development, not vanity metrics

### Adaptive Challenge

- [ ] The product adjusts difficulty based on user performance
- [ ] Users who are struggling receive easier tasks or additional support
- [ ] Users who are excelling are offered greater challenges
- [ ] There is always a "next level" or new dimension to explore
- [ ] The difficulty curve is gradual, not sudden

### Feedback Quality

- [ ] Feedback is immediate (within seconds of the action)
- [ ] Feedback is specific (identifies exactly what to improve)
- [ ] Feedback is actionable (suggests a concrete next step)
- [ ] Feedback is framed in growth terms ("not yet" rather than "wrong")
- [ ] Feedback comes at appropriate frequency (not too sparse, not overwhelming)

### Flow Support

- [ ] Clear goals exist for every activity
- [ ] Distractions are minimized during focused tasks
- [ ] The challenge-skill balance is maintained
- [ ] Users feel a sense of control over the outcome
- [ ] Natural break points exist (not artificial interruptions)

### Team Mastery

- [ ] Team members have access to learning resources and budgets
- [ ] Stretch assignments are available for those ready for them
- [ ] Failure is treated as a learning opportunity
- [ ] Internal knowledge sharing is encouraged and facilitated
- [ ] Skill development is part of performance conversations
- [ ] Mentorship relationships exist and are supported


<!-- ============================================================ -->
<!-- FILE: references/purpose.md -->

# Purpose: The Yearning to Serve Something Larger Than Ourselves

Purpose is the context that gives autonomy direction and mastery meaning. Without purpose, autonomy becomes aimless freedom and mastery becomes hollow skill-building. When people connect their actions to something they care about beyond themselves -- a mission, a community, a cause -- motivation becomes self-sustaining and resilient. This reference provides frameworks for building purpose into products, teams, and organizations.

## Three Expressions of Purpose

Daniel Pink identifies three ways that purpose manifests in organizations and products. Authentic purpose requires alignment across all three.

### Purpose Goals

What the organization or product is trying to achieve beyond profit.

| Weak Purpose Goal | Strong Purpose Goal |
|-------------------|---------------------|
| "Increase shareholder value" | "Organize the world's information and make it universally accessible" (Google) |
| "Be the market leader" | "Accelerate the world's transition to sustainable energy" (Tesla) |
| "Maximize revenue" | "Give people the power to build community and bring the world closer together" (Meta) |
| "Grow user base" | "To plant 1 billion trees by making search sustainable" (Ecosia) |

**Key test:** Would this goal still matter even if the organization didn't profit from it? If yes, it's a genuine purpose goal.

### Purpose Words

The language an organization uses reveals whether it operates from purpose or profit.

| Profit-Oriented Language | Purpose-Oriented Language |
|--------------------------|--------------------------|
| Users / consumers | Members / community / people |
| Employees / headcount | Team members / associates / colleagues |
| Revenue targets | Impact goals |
| Market share | People served |
| User acquisition | Community growth |
| Monetization | Value creation |
| Engagement metrics | Meaningful interactions |
| Churn rate | People we lost (and why) |

**Why words matter:** Language shapes thinking. When a company calls people "users," it frames them as resources to be consumed. When it calls them "community members," it frames the relationship as reciprocal. The words you choose internally shape the culture and decisions externally.

### Purpose Policies

Actions and policies that demonstrate purpose is real, not just rhetoric.

| Company | Purpose Policy | Why It's Credible |
|---------|---------------|-------------------|
| Patagonia | "Don't Buy This Jacket" campaign | Actively discouraged consumption during peak sales |
| REI | #OptOutside (closed on Black Friday) | Sacrificed the biggest retail sales day of the year |
| Costco | Pays above-market wages with full benefits | Reduced profit margin to honor employee commitment |
| Salesforce | 1-1-1 model (1% equity, 1% product, 1% time to charity) | Baked into corporate structure from founding |
| Buffer | Full salary and equity transparency | Published all salaries publicly |

**Key test:** Does the policy cost the organization something? Purpose policies that are free or profitable aren't credible signals.

## Purpose-Driven Product Design

### Making Impact Visible

The most effective purpose-driven design makes the user's positive impact tangible and specific.

| Pattern | How It Works | Example |
|---------|-------------|---------|
| **Impact counter** | Running total of user's contribution | Wikipedia: "Your edits have been viewed X times" |
| **Specific attribution** | Show exactly where impact landed | Charity: Water shows GPS coordinates of funded wells |
| **Aggregate impact** | Show collective community achievement | Ecosia: "Our community has planted 200M+ trees" |
| **Before/after** | Visualize the change created | DonorsChoose: photos from classrooms funded |
| **Progress toward goal** | Show contribution to a larger objective | Kickstarter: funding progress bar |
| **Impact stories** | Narratives of real people affected | Kiva: stories from loan recipients |

### Connecting Individual Actions to Collective Impact

Users are more motivated when they can see how their small action contributes to a larger outcome.

| User Action | Individual Frame (Weak) | Collective Frame (Strong) |
|------------|------------------------|--------------------------|
| Using a search engine | "You searched the web" | "Your searches helped plant 47 trees this month" (Ecosia) |
| Writing a review | "You wrote a review" | "Reviews like yours helped 1,200 people make better decisions this week" |
| Completing a workout | "You burned 300 calories" | "Our community ran the equivalent of Earth to Moon this month" (Strava) |
| Answering a question | "You answered a question" | "Your answer was viewed 5,000 times and helped 200 people" (Stack Overflow) |
| Making a purchase | "Order confirmed" | "With this purchase, a meal was provided to a child in need" (TOMS) |

### Building Purpose into Features

| Feature Area | Without Purpose | With Purpose |
|-------------|----------------|--------------|
| **Onboarding** | "Here's how the app works" | "Here's why this app exists and what we're building together" |
| **Empty states** | "No data yet" | "Start contributing to [mission] by [first action]" |
| **Milestones** | "You've used the app 100 times" | "You've helped 100 people through your contributions" |
| **Notifications** | "Come back! You haven't logged in" | "Your community needs you: 5 questions await your expertise" |
| **Settings** | "Manage your preferences" | "Choose how you want to make a difference" |
| **Cancellation** | "Are you sure? You'll lose your data" | "You've helped X people. Here's what you'll miss." |

## Purpose in Organizations

### Beyond Profit Maximization

Pink argues that the most motivated organizations treat profit as a necessary condition (fuel for the purpose), not the purpose itself.

**The purpose spectrum:**

| Level | Orientation | Example |
|-------|-----------|---------|
| **1. Profit only** | "We exist to make money" | Most publicly traded companies (stated or unstated) |
| **2. Profit + social responsibility** | "We make money and give some back" | Corporate CSR programs |
| **3. Purpose with profit** | "We exist for a purpose and sustain it through profit" | Patagonia, Ecosia |
| **4. Purpose first** | "Our purpose comes first; we figure out sustainability" | Wikipedia, many nonprofits |

**Finding the balance:** Level 3 is the most sustainable for most organizations. Pure purpose (level 4) struggles with sustainability. Pure profit (level 1) struggles with motivation and talent retention.

### Purpose-Driven Messaging That Resonates

| Principle | Description | Example |
|-----------|-------------|---------|
| **Specific, not vague** | Concrete impact, not abstract values | "We've provided clean water to 15 million people" vs. "We care about the environment" |
| **Verifiable, not claimed** | Show evidence, not assertions | Published impact reports with third-party verification |
| **Costly, not free** | Purpose requires sacrifice to be credible | "We turned down a $10M contract because it conflicted with our mission" |
| **Consistent, not occasional** | Integrated into daily operations, not annual events | Everyday decisions reflect purpose, not just PR moments |
| **User-centered, not company-centered** | Frame purpose in terms of what the user contributes | "You helped plant 47 trees" vs. "We planted 1M trees" |

## Purpose Audit for Products

### Mission Clarity

- [ ] The product has a stated mission beyond "make money" or "grow users"
- [ ] The mission is visible to users (not buried in an About page)
- [ ] New features are evaluated against the mission (not just revenue impact)
- [ ] The mission is specific enough to guide decisions

### Impact Visibility

- [ ] Users can see the impact of their actions
- [ ] Impact is specific and concrete (numbers, stories, locations)
- [ ] Aggregate community impact is visible
- [ ] Impact data is updated in real-time or near real-time
- [ ] Milestones celebrate meaningful impact, not vanity metrics

### Community Connection

- [ ] Users feel part of something bigger than individual use
- [ ] There are shared goals that the community works toward
- [ ] Users can see other people's contributions and impact
- [ ] The product facilitates genuine human connection
- [ ] Community achievements are celebrated collectively

### Values Alignment

- [ ] The product's business model aligns with its stated purpose
- [ ] The company's actions match its words (no purpose-washing)
- [ ] Users trust that the company means what it says
- [ ] Difficult decisions are made in favor of purpose over short-term profit

## Purpose Audit for Teams and Organizations

### Leadership

- [ ] Leaders regularly articulate why the work matters
- [ ] Strategic decisions are explained in terms of purpose, not just profit
- [ ] Leaders model purpose-driven behavior (not just talk about it)
- [ ] Purpose is part of hiring conversations and criteria

### Culture

- [ ] Team members can articulate why their work matters
- [ ] Individual contributions are connected to organizational impact
- [ ] Purpose is discussed in team meetings and retrospectives
- [ ] The organization's language reflects purpose (see Purpose Words above)

### Policies

- [ ] At least one policy demonstrates purpose at a cost to profit
- [ ] Compensation and incentives align with purpose goals
- [ ] The organization measures impact, not just financial performance
- [ ] Purpose is part of the performance review conversation

## Real-World Purpose Examples

### Patagonia

**Mission:** "We're in business to save our home planet."

**Purpose actions:**
- "Don't Buy This Jacket" campaign actively discouraged consumption
- Donates 1% of sales to environmental causes (1% for the Planet)
- Worn Wear program repairs and resells used clothing
- Sued the federal government to protect public lands
- Founder transferred ownership to a trust dedicated to fighting climate change

**Why it works:** Every action costs the company something. The purpose is embedded in the business model, not layered on top.

### TOMS

**Original model:** Buy one pair of shoes, TOMS gives one pair to a child in need.

**Evolution:** Shifted from one-for-one to investing 1/3 of profits in grassroots good, including community organizations.

**Lesson:** The original model was powerful for purpose-driven messaging but faced criticism about dependency and undermining local economies. TOMS evolved, demonstrating that purpose models must adapt.

### Wikipedia

**Mission:** "Imagine a world in which every single person on the planet is given free access to the sum of all human knowledge."

**Purpose mechanics:**
- Entirely volunteer-written (no payment, pure purpose)
- Transparent editing history (every contribution visible)
- Annual donation campaigns emphasize mission, not features
- No advertising (purpose over revenue)

**Why it works:** Contributors edit because they believe in the mission. There is no extrinsic reward for editing Wikipedia. The intrinsic satisfaction of contributing to human knowledge drives millions of edits per month.

### Charity: Water

**Mission:** Bring clean and safe drinking water to every person on the planet.

**Purpose mechanics:**
- 100% of public donations go to projects (operating costs funded separately)
- GPS coordinates published for every funded well
- Photos and completion reports for every project
- Donors can see exactly where their money went

**Why it works:** Radical transparency removes skepticism. When donors see the exact well their money funded, purpose becomes tangible.

### Ecosia

**Mission:** Use search engine profits to plant trees.

**Purpose mechanics:**
- Counter shows total trees planted (200M+)
- Personal counter shows each user's contribution
- Financial reports published monthly
- Runs on renewable energy

**Why it works:** Every search feels like a micro-contribution. The counter makes the abstract ("I used a search engine") into the concrete ("I helped plant a tree").

## Purpose vs. Purpose-Washing: Authenticity Matters

### Red Flags of Purpose-Washing

| Signal | What It Looks Like | Why It Fails |
|--------|-------------------|-------------|
| **Purpose without cost** | "We care about X" but take no costly action | Users see through cheap talk |
| **Purpose as marketing** | Purpose campaign during PR crisis | Perceived as manipulative |
| **Selective purpose** | Ethical in one area, exploitative in another | Inconsistency destroys credibility |
| **Vague purpose** | "Making the world a better place" | Too abstract to be meaningful or verifiable |
| **Purpose that contradicts business model** | "We value your privacy" from a surveillance company | Actions speak louder than statements |
| **Purpose that appears only after scandal** | "We've always cared about X" after a public incident | Reactive purpose is transparent damage control |

### Authenticity Checklist

- [ ] The purpose existed before it was publicly communicated
- [ ] The purpose has cost the organization something tangible
- [ ] Leadership makes decisions that favor purpose over short-term profit
- [ ] Employees believe the purpose is genuine (check internal surveys)
- [ ] External observers (media, users, partners) validate the purpose claim

## Measuring Purpose Engagement

### For Products

| Metric | What It Measures | How to Track |
|--------|-----------------|-------------|
| **Mission awareness** | Do users know the product's purpose? | Survey: "In your words, what is [product]'s mission?" |
| **Impact engagement** | Do users interact with impact features? | Click-through on impact dashboards, donation flows |
| **Purpose-driven retention** | Do purpose-aware users retain better? | Cohort analysis: users who engaged with purpose content vs. those who didn't |
| **Word of mouth** | Do users recommend because of purpose? | NPS follow-up: "Why did you recommend us?" |
| **Willingness to pay** | Do users pay more for purpose-aligned products? | Price sensitivity testing among purpose-aware segments |

### For Teams

| Metric | What It Measures | How to Track |
|--------|-----------------|-------------|
| **Mission articulation** | Can team members explain why the work matters? | Ask in 1:1s or anonymous surveys |
| **Discretionary effort** | Do people go beyond minimum requirements? | Manager observation, project quality metrics |
| **Retention** | Do purpose-connected employees stay longer? | Turnover analysis by engagement scores |
| **Recruitment** | Does purpose attract candidates? | Ask in interviews: "Why do you want to work here?" |
| **Decision quality** | Do teams reference purpose in decision-making? | Observe meeting discussions, decision documentation |


<!-- ============================================================ -->
<!-- FILE: references/type-i.md -->

# Type I vs. Type X: Intrinsic and Extrinsic Behavioral Styles

Daniel Pink distinguishes between two behavioral types that describe how people relate to motivation. Type X (extrinsic) behavior is fueled by external rewards -- money, status, praise, grades. Type I (intrinsic) behavior is fueled by the inherent satisfaction of the activity itself -- autonomy, mastery, purpose. Understanding this distinction is essential for designing products, teams, and cultures that cultivate lasting motivation.

## Type I and Type X: Detailed Comparison

| Dimension | Type X (Extrinsic) | Type I (Intrinsic) |
|-----------|---------------------|---------------------|
| **Primary fuel** | External rewards and recognition | Internal satisfaction and growth |
| **Relationship to effort** | Effort is a cost to be minimized | Effort is the path to improvement |
| **Time horizon** | Short-term (next reward cycle) | Long-term (sustained growth) |
| **Relationship to goals** | Goals set by others; optimize for metric | Self-set goals; optimize for learning |
| **Response to failure** | Avoidance, shame, blame | Analysis, adjustment, persistence |
| **Response to challenge** | Threat (might not get the reward) | Opportunity (chance to grow) |
| **Relationship to money** | Money is the primary motivator | Money is necessary but not sufficient |
| **Sustainability** | Depletes over time (hedonic adaptation) | Renews over time (compound growth) |
| **Social comparison** | Constant (am I ahead of others?) | Occasional (am I ahead of my past self?) |
| **Creative output** | Safe, conventional, reward-optimized | Experimental, exploratory, interest-driven |
| **Mindset** | Tends toward fixed mindset | Tends toward growth mindset |
| **Well-being** | Lower life satisfaction, higher stress | Higher life satisfaction, lower burnout |

## Characteristics of Type I Behavior

### What Type I Is

- **Self-directed:** Type I individuals set their own goals and define their own success criteria
- **Mastery-oriented:** They pursue improvement for its own sake, not for external validation
- **Purpose-connected:** They care about why they're doing something, not just what they get for it
- **Resilient:** Setbacks are data points for adjustment, not reasons to quit
- **Long-term focused:** Willing to sacrifice short-term rewards for long-term growth
- **Intrinsically curious:** Ask "why" and "what if" rather than "what's in it for me"

### What Type I Is Not

| Misconception | Reality |
|--------------|---------|
| "Type I people don't care about money" | They care about fair compensation; they just don't need it as primary motivation |
| "Type I people are always happy" | They experience frustration, especially when autonomy is restricted |
| "Type I is a personality trait" | It's a behavioral style that can be cultivated |
| "Type I people are lone wolves" | Many are deeply collaborative, driven by shared purpose |
| "Type I means no ambition" | Type I individuals are often highly ambitious -- about mastery and impact, not status |

### The Renewable Resource Advantage

Type X motivation depletes: you need bigger rewards, more recognition, higher status just to maintain the same level of engagement. Type I motivation compounds: the better you get, the more interesting the work becomes, and the more motivated you are to continue.

| Year | Type X Engagement | Type I Engagement |
|------|------------------|-------------------|
| 1 | High (new rewards are exciting) | Moderate (still learning the domain) |
| 2 | Moderate (same rewards feel smaller) | Growing (skills unlock new challenges) |
| 3 | Low (reward fatigue, looking elsewhere) | High (deep competence, flow states frequent) |
| 5 | Disengaged or gone (unless rewards escalate) | Peak (mastery pursuit is deeply satisfying) |
| 10 | Burnout (if still relying on external fuel) | Sustained (purpose and mastery continue to deepen) |

## Type I Is Made, Not Born

This is the most actionable insight in Drive: Type I behavior is not an innate personality trait. It's a set of behaviors that can be cultivated through environment design.

### The Evidence

**Deci & Ryan's Self-Determination Theory** demonstrates that when environments support autonomy, competence, and relatedness, people naturally move toward intrinsic motivation. When environments are controlling, people move toward extrinsic motivation.

**Dweck's Mindset Research** shows that a growth mindset (the foundation of Type I) can be developed through targeted interventions. Students told that intelligence is malleable improved performance compared to control groups.

**Pink's conclusion:** Organizations and products don't find Type I people -- they create the conditions where Type I behavior emerges.

### The Shift Sequence

```
1. Remove controlling elements  →  Reduce Type X triggers
2. Ensure baseline fairness     →  Take money off the table
3. Add autonomy                 →  Give choice and control
4. Enable mastery               →  Provide challenge and feedback
5. Connect to purpose           →  Link work to something meaningful
6. Model Type I behavior        →  Leaders demonstrate intrinsic motivation
```

## Cultivating Type I in Product Users

### Design for Intrinsic Engagement

| Strategy | How It Works | Product Example |
|----------|-------------|-----------------|
| **Remove extrinsic dependency** | Reduce reliance on points, badges, external rewards | Remove daily login bonuses; make the product inherently valuable |
| **Enable autonomy** | Give users control over their experience | Let users customize dashboards, choose learning paths |
| **Support mastery** | Provide clear progress and adaptive challenge | Show skill growth over time, adjust difficulty |
| **Connect to purpose** | Help users see why the product matters to them | Link activity to personal goals or community impact |
| **Foster curiosity** | Create moments of discovery and surprise | Hidden features, easter eggs, "did you know" moments |
| **Celebrate growth** | Recognize improvement over achievement | "You've improved 40% this month" vs. "Top 10% badge" |

### User Type I Indicators

Signs that your users are operating in Type I mode:

| Indicator | What It Looks Like |
|-----------|-------------------|
| Voluntary exploration | Users try features without being prompted |
| Self-set goals | Users create their own challenges beyond what you designed |
| Community contribution | Users help other users without rewards |
| Feedback volunteering | Users suggest improvements because they care |
| Long sessions | Users spend time because they're absorbed, not obligated |
| Return without prompts | Users come back without notification nudges |
| Creative use | Users use the product in ways you didn't anticipate |

### User Type X Warning Signs

Signs that your product is fostering Type X dependency:

| Warning Sign | What It Means |
|-------------|---------------|
| Users only engage when rewards are active | Intrinsic motivation is absent |
| Usage drops immediately when rewards change | External rewards were the only driver |
| Users game metrics without real engagement | Optimizing for reward, not value |
| Users ask "what do I get?" before trying features | Transactional relationship with the product |
| Users complain rewards are "not enough" | Hedonic adaptation; reward escalation cycle |

## Cultivating Type I in Team Members

### Manager Behaviors That Foster Type I

| Behavior | Why It Works | How to Implement |
|----------|-------------|-----------------|
| **Give context, not commands** | People need to understand "why" to self-direct | Start directives with "Here's why this matters..." |
| **Ask before telling** | Engaging people's thinking builds ownership | "What do you think we should do?" before prescribing |
| **Provide choice** | Even small choices increase autonomy perception | "Would you prefer to tackle A or B first?" |
| **Praise effort, not talent** | Growth mindset framing encourages persistence | "Your preparation really showed" vs. "You're so smart" |
| **Treat failure as data** | Removes fear that kills exploration | "What did we learn?" not "Who's responsible?" |
| **Share the big picture** | Connects daily work to meaningful outcomes | Regular mission-connection in team communication |
| **Remove unnecessary controls** | Surveillance and micromanagement signal distrust | Reduce reporting requirements, status checks |

### Manager Behaviors That Foster Type X (Avoid These)

| Behavior | Why It Hurts | What to Do Instead |
|----------|-------------|-------------------|
| Micromanaging process | Strips technique autonomy | Define outcomes, not steps |
| Stack-ranking team members | Creates competition, not collaboration | Evaluate against personal growth |
| Rewarding compliance | Signals that obedience matters more than thinking | Reward initiative and creative problem-solving |
| Using fear of consequences | Triggers defensive behavior | Create psychological safety |
| Ignoring intrinsic motivators | Sends the message that only metrics matter | Ask what energizes people; build on it |
| Over-monitoring hours and activity | Signals distrust | Focus on output and impact |

## Type I Toolkit

### Autonomy Audits

Run quarterly to assess whether your product or team supports autonomy.

| Area | Question | Score (1-5) |
|------|----------|-------------|
| Task | Can people choose what they work on (at least sometimes)? | ___ |
| Time | Can people choose when they work? | ___ |
| Technique | Can people choose how they approach the work? | ___ |
| Team | Can people choose who they collaborate with? | ___ |
| **Total** | | **/20** |

**Interpretation:** Below 12 = autonomy-restricted environment. 12-16 = moderate autonomy. 17-20 = autonomy-supportive.

### Flow Enablement Assessment

| Condition | Present? | Notes |
|-----------|----------|-------|
| Clear goals for every task | Yes / No | |
| Immediate feedback on performance | Yes / No | |
| Challenge matched to skill level | Yes / No | |
| Minimal interruptions during focused work | Yes / No | |
| Sense of control over the outcome | Yes / No | |

**Score:** 4-5 "Yes" = flow-supportive. 2-3 = partially supportive. 0-1 = flow-hostile.

### Purpose Connection Check

| Question | Answer |
|----------|--------|
| Can every team member articulate why the work matters? | |
| Do team conversations reference impact, not just metrics? | |
| Would team members do this work even if it paid 20% less? | |
| Do people speak proudly about their work outside the office? | |
| Is the organization's mission visible in daily decisions? | |

## Moving from Type X to Type I: Transition Strategies

### For Individuals

| Stage | Action | Duration |
|-------|--------|----------|
| **Awareness** | Recognize extrinsic dependencies (what are you doing only for the reward?) | 1-2 weeks |
| **Baseline** | Ensure financial security (take money off the table) | Ongoing |
| **Experiment** | Try activities purely for interest, with no goal or reward | 2-4 weeks |
| **Reframe** | When catching yourself thinking "what's in it for me," ask "what interests me here?" | Ongoing |
| **Practice** | Deliberately choose challenging tasks that develop skills | Ongoing |
| **Connect** | Link daily activities to personal values and larger purpose | Ongoing |

### For Organizations

| Phase | Action | Timeline |
|-------|--------|----------|
| **Assess** | Survey current motivation drivers across the organization | Month 1 |
| **Baseline** | Ensure compensation is fair and competitive (remove money as an issue) | Month 1-3 |
| **Pilot** | Introduce autonomy in one team (FedEx days, flexible hours, ROWE) | Month 2-4 |
| **Learn** | Gather data on engagement, productivity, retention in pilot team | Month 4-6 |
| **Expand** | Roll out autonomy, mastery, and purpose practices to more teams | Month 6-12 |
| **Embed** | Make AMP principles part of hiring, onboarding, and promotion criteria | Month 12+ |

## Type I Assessment for Individuals

Rate yourself or team members on each dimension (1 = strongly disagree, 5 = strongly agree).

| Statement | Score (1-5) |
|-----------|-------------|
| I am driven more by interest in the work than by external rewards | ___ |
| I seek challenges that stretch my abilities | ___ |
| I continue working on problems even when no one is watching | ___ |
| Failure motivates me to try different approaches | ___ |
| I set my own standards rather than relying on others' expectations | ___ |
| I care more about getting better than about being recognized | ___ |
| I can articulate why my work matters beyond the paycheck | ___ |
| I feel energized by difficult work, not drained by it | ___ |
| I am more interested in learning than in proving myself | ___ |
| I would do some version of this work even if I weren't paid for it | ___ |
| **Total** | **/50** |

**Interpretation:**
- 40-50: Strong Type I orientation
- 25-39: Mixed; context-dependent (common and healthy)
- 10-24: Predominantly Type X; environment may be the cause

## Organizational Type I Culture Indicators

### Present in Type I Cultures

| Indicator | Observable Sign |
|-----------|----------------|
| High voluntary initiative | People start projects without being asked |
| Low voluntary turnover | People stay because they want to, not because they have to |
| Knowledge sharing | People teach each other freely |
| Constructive dissent | People challenge ideas respectfully |
| After-hours passion | People talk about their work enthusiastically outside work |
| Internal mobility | People move between teams to follow interest |
| Experimentation | Failure is discussed openly and without blame |

### Present in Type X Cultures

| Indicator | Observable Sign |
|-----------|----------------|
| Clock-watching | People leave at exactly the designated end time |
| Minimal effort | People do the minimum required and no more |
| Information hoarding | Knowledge is power; people don't share |
| Blame culture | Mistakes lead to punishment, not learning |
| Resume-polishing | People optimize for their next job, not current work |
| High attrition | People leave as soon as a better offer appears |
| "Not my job" | People avoid anything outside their defined role |

## Type I in Hiring and Onboarding

### Hiring for Type I Orientation

| Interview Question | Type I Signal | Type X Signal |
|-------------------|--------------|---------------|
| "Why do you want to work here?" | Mission, learning, challenge | Salary, title, brand name |
| "Tell me about a project you're proud of" | Describes growth and learning | Describes recognition and rewards |
| "What do you do outside of work?" | Pursues interests and skills | Focuses on status or consumption |
| "Describe a time you failed" | Describes what they learned | Deflects blame or minimizes |
| "What would you work on if you had total freedom?" | Has a specific, passionate answer | "Whatever the company needs" |

### Onboarding for Type I Development

| Week | Type I Onboarding Practice |
|------|---------------------------|
| **Week 1** | Connect new hire to organizational purpose; introduce the "why" before the "how" |
| **Week 2** | Let the new hire choose their first project from a menu of options |
| **Week 3** | Pair with a self-selected mentor; encourage questions and exploration |
| **Week 4** | First solo contribution; provide immediate, growth-oriented feedback |
| **Month 2** | Introduce stretch opportunities; ask what they want to learn |
| **Month 3** | Review: "What's energizing you? What's draining you? How can we adjust?" |

### Sustaining Type I Over Time

| Quarter | Practice |
|---------|----------|
| **Q1** | Set personal growth goals alongside team goals |
| **Q2** | FedEx day or hack week -- self-directed project time |
| **Q3** | Skill-swap: teach something you know, learn something new |
| **Q4** | Reflection: "How have I grown this year? What do I want next?" |
