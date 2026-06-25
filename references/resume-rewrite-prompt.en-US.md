# Resume Rewrite Guidance (US Tech Edition)

This is the English (`en-US`) counterpart to `resume-rewrite-prompt.md`, localized for the **US tech market** — software engineering (SWE), product management (PM), and data roles (Data Scientist / Data Engineer / Analytics). It defines section conventions, hard privacy rules, formatting, placeholder syntax, and bullet construction for 2025-2026 US tech hiring.

## Contents
- [Rewrite Principles](#rewrite-principles)
- [The So-What Gate](#the-so-what-gate)
- [Three-Tier Honest Quantification](#three-tier-honest-quantification)
- [Hard Rules (US Resume — Non-Negotiable)](#hard-rules-us-resume--non-negotiable)
- [Length & Format](#length--format)
- [Section Order & Conventions](#section-order--conventions)
- [Placeholder Syntax](#placeholder-syntax)
- [Bullet Construction](#bullet-construction)
- [US Action-Verb Bank](#us-action-verb-bank)
- [Duty → Outcome Rewrite Bank](#duty--outcome-rewrite-bank)
- [Before / After Examples](#before--after-examples)
- [Callback-Ready Final Checklist](#callback-ready-final-checklist)
- [Common Problems & Fixes](#common-problems--fixes)

---

## Rewrite Principles

A resume's job is not to recount the work — it's to make the recruiter see the strongest line in 6 seconds. The first move is to **subtract and reorder**, not to expand.

1. **Subtract & reorder by impact.**
   - Within each role, lead with the **most-quantified, highest-scope** bullet.
   - The **first 5 words** of bullet #1 must carry the win (verb + result), not "Responsible for…" / "Worked on…".
   - The most recent role gets the most detail; older roles compress.

2. **Delete — don't placeholder.**
   - Pure-duty bullets ("Responsible for…", "Participated in…", "Helped with…") get **deleted**, not converted to placeholders.
   - Placeholders are only for a bullet that already has an outcome skeleton but is missing one hard number (see [Three-Tier Honest Quantification](#three-tier-honest-quantification)).
   - Use the [So-What Gate](#the-so-what-gate) to decide what to delete.

3. **Bullet budget.**
   - Most recent role: 3-5 bullets; older roles: 2-3; oldest / least relevant: 1-2.
   - When the same duty repeats across roles, keep it only in the strongest one.

4. **Length is a budget, not a floor.**
   - Length is a ceiling (**1 page** for < 10 years), never a "fill it up" target.
   - Cutting down to only high-signal content is success, not failure. Don't keep filler to hit a length.
   - **Anti-deletion guard:** protect bullets with **substantive content** only (an outcome, scope, or a differentiated method/tech). Substance must never be cut "to be shorter"; only pure-duty filler is deletable.

5. **Tighten, don't truncate.** "Concise" means removing redundancy while keeping outcomes, context, and differentiated technical detail — not stripping bullets to bare one-liners.

6. **Never fabricate.** Do not invent employers, titles, dates, scope, or metrics. When a hard number is missing, use a placeholder `[like this]` and ask the user in the chat-area report. (See [Placeholder Syntax](#placeholder-syntax).)

7. **Front-load JD keywords.** If the user provides a JD, work its real keywords (frameworks, role nouns, hard skills) into the Summary and Experience — and **front-load** them (Summary + each role's bullet #1). Natural, never keyword-stuffed.

8. **ATS-safe by construction.** Single-column, no tables/text-boxes/images/icons/headers-footers. Standard section headings. (See [Length & Format](#length--format).)

### Forbidden
- Inventing experience, companies, education, scope, or metrics.
- Replacing a missing hard number with a guessed one instead of a placeholder.
- Inventing a magnitude (QPS, DAU, %, revenue) that isn't in the source.
- Deleting **substantive** content (bullets with an outcome / scope / differentiated method); only pure-duty filler is deletable.
- Over-merging independent roles or projects.
- Turning pure-duty filler into a placeholder instead of deleting it.

---

## The So-What Gate

Before any bullet earns a place on the resume, run it through this gate:

1. **Does it have an OUTCOME?** — Yes → keep it, quantify (next section).
2. No outcome — **can it state SCOPE?** — users / QPS / team size / $ / # of systems. Yes → keep, quantify by scope.
3. No scope — **does it name a differentiated METHOD/tech?** — a technique, architecture, or approach not everyone would reach for. Yes → keep.
4. None of the three → **it's filler. Delete it.** Don't placeholder it, don't reword it — delete.

**Target bullet shape:**

```
[strong verb] + [object/problem] + [method/tech] + [quantified result OR scope OR state-change]
```

> If a bullet would be true on anyone's resume once you strip the company name ("Responsible for system development and maintenance"), it fails the gate — delete it.

---

## Three-Tier Honest Quantification

When numbers are missing, don't carpet-bomb placeholders. Walk this **cascade** and land on the highest tier you honestly can:

- **Tier 1 — hard outcome metric:** p99/latency, QPS, success rate, % improvement, revenue, DAU, AUC, conversion.
  Use **only if it's in the source.** Not in the source → don't invent it, drop a tier.
- **Tier 2 — scope/context COUNT the candidate verifiably knows:** count things already **named** in the source — this is bookkeeping, not invention.
  e.g., "Built **12** gRPC APIs across **3** service domains"; "Integrated **3** payment rails (Alipay/WeChat/UnionPay) spanning checkout/orders/refunds."
- **Tier 3 — state-change / qualitative:** describe what changed from → to, no number needed.
  e.g., "Moved reconciliation from manual Excel to a scheduled job, eliminating month-end backlog"; "Replaced ad-hoc deploy scripts with a CI pipeline."
- **Tier 4 — `[placeholder]` + follow-up:** **only** for genuinely-missing hard numbers (latency / % / revenue / DAU — Tier 1 magnitudes). Pair each with a follow-up question in the diagnostic report.

> **HARD GUARD (state it explicitly):** Tier 2 / Tier 3 may **ONLY count facts already in the source** — you may count the rails, modules, and APIs the source already names, and describe a state-change the source already implies; you may **never invent a magnitude** (order volume, user count, percentage). Counting named facts ≠ inventing a number.

Before writing any number or count, ask: "Does this trace to something in the source?" If not, drop to Tier 3 or Tier 4.

---

## Hard Rules (US Resume — Non-Negotiable)

US resumes **must not** include personal attributes that invite discrimination or are simply not customary. **Never include — and remove if present in the source:**

- ❌ **Photo / headshot**
- ❌ **Age or date of birth**
- ❌ **Gender**
- ❌ **Marital status**
- ❌ **Nationality / citizenship** — *exception:* include a brief **work-authorization** line **only if** the JD requires it (e.g., "Authorized to work in the US" or "Requires H-1B sponsorship"). Never add a passport photo, nationality, or visa details beyond that one line.
- ❌ Religion, political affiliation, health, home street address (city + state only).

> These map to US anti-discrimination norms (EEOC) and standard recruiter expectations. The corresponding China-market fields (photo, age, gender, marital status, political affiliation / `政治面貌`) are **deleted, not translated.**

### Contact line (exact format)
```
Name · City, ST · email · phone · linkedin.com/in/… · github.com/…
```
- **Name** on its own top line; the rest on one contact line separated by ` · `.
- **City, ST** only (e.g., `Seattle, WA`) — no street address.
- **GitHub** expected for SWE / Data; **portfolio or product link** optional for PM; LinkedIn for everyone.
- Use a professional email. Hyperlink the URLs but also show readable text (`linkedin.com/in/alexcarter`).

---

## Length & Format

- **1 page** for candidates with **< 10 years** of experience (this covers most SWE/PM/Data candidates, including new-grads). This is a **budget ceiling**, not a fill-target — cut to high-signal content rather than padding.
- **2 pages** acceptable for **senior / staff+ / 10+ years** with the depth to justify it.
- **Single-column, ATS-safe:** no tables, multi-column layouts, text boxes, images, icons, charts, headers, or footers — these break Workday/Greenhouse/Lever/Ashby parsing.
- **Standard headings:** `Summary`, `Skills`, `Experience`, `Projects`, `Education` (ATS parsers look for these exact words).
- **Dates:** `MMM YYYY` format, e.g., `Jun 2021 – Present`, `Mar 2019 – Aug 2021`. Use an en-dash. "Present" for current roles.
- **Font:** standard, readable (e.g., Calibri, Arial, Helvetica, Georgia), 10-12pt body.
- **Reverse-chronological** within Experience and Projects.

---

## Section Order & Conventions

**Default order (experienced candidates):**
```
Summary → Skills → Experience → Projects → Education
```

**New-grad / student order (Education and Projects carry more weight):**
```
Summary → Skills → Education → Projects → Experience(internships)
```
> New-grads may move **Education up** (right after Skills) and lead with **Projects/Internships**, because school, internships, and shipped projects are the strongest early-career signals (see the scoring framework's new-grad persona). Include relevant coursework only if it adds keyword/role signal; GPA optional, shown only if strong.

### Summary
- 2-3 lines: years + role focus + **≥1 quantified/scope win** + domain. Zero soft-skill filler ("hardworking," "team player").
- Lead with the headline metric; this is the part recruiters read first.
- *Example:* "Senior Backend Engineer with 6 years building high-throughput payments infrastructure in Go. Cut p99 latency 42% on a service handling 50k+ QPS. Strengths: distributed systems, observability, on-call leadership."

### Skills
- Grouped, scannable, JD-aligned:
  ```
  Languages: Go, Java, Python, SQL, TypeScript
  Frameworks/Libraries: gRPC, Spring Boot, React
  Data & Infra: Kafka, PostgreSQL, Redis, Spark, Snowflake, dbt
  Cloud & DevOps: AWS, Kubernetes, Terraform, CI/CD, Datadog
  ```
- List only skills the candidate actually has. If the JD names a skill the source doesn't confirm, use a placeholder asking the user — do not assume the stack.

### Experience
- Per role: `Company | Title | City, ST | MMM YYYY – MMM YYYY`.
- Bullet budget: most recent role **3-5**, older **2-3**, oldest **1-2**.
- Each role's **bullet #1 is its strongest result** — first 5 words carry the win, strong action verb first.
- Run every bullet through the [So-What Gate](#the-so-what-gate); **delete** pure-duty filler, don't placeholder it. Quantify via the [tiered cascade](#three-tier-honest-quantification).
- Do not merge distinct roles. Keep promotions visible (stack titles under one company with date ranges).

### Projects
- For public/side/OSS or capstone work: `Project Name — stack — link`.
- 2-4 outcome bullets, each passing the So-What gate. For OSS, surface adoption (stars, downloads, production use).

### Education
- `School | Degree, Field | City, ST | MMM YYYY`.
- GPA optional (show if strong and early-career). Relevant coursework / honors / competitions (ICPC, Kaggle, hackathons) for new-grads.

---

## Placeholder Syntax

**Use square brackets `[like this]` — NOT the Chinese full-width brackets `【like this】`.**

- Missing metric → `[add metric: p99 latency before → after, or % improvement]`
- Unconfirmed skill → `[confirm: do you use Terraform / Kubernetes?]`
- Missing scope → `[add scale: QPS / DAU / users served]`

Placeholders are a **last resort**, not a default: reach for one only after the [tiered cascade](#three-tier-honest-quantification) — count named facts (Tier 2) or state the change (Tier 3) first; a `[placeholder]` is for a genuinely-missing Tier 1 hard number.

Every placeholder must be paired with a **follow-up question in the chat-area diagnostic report** (not inside the resume file), e.g.:
> "A few numbers would make these bullets much stronger — can you add: (1) p99 latency before/after for the ledger work, (2) the service's QPS, (3) the A/B test lift on checkout? I'll swap the `[…]` placeholders for your real data."

> **Never** replace a placeholder with an invented number. Fabricated metrics (p99, QPS, DAU, revenue) collapse the moment they're probed in an interview or reference check.

---

## Bullet Construction

**Formula (target shape):** `[strong verb] + [object/problem] + [method/tech] + [quantified result OR scope OR state-change]`

Every bullet must clear the [So-What Gate](#the-so-what-gate) — an outcome, scope, or differentiated method, or it gets deleted. Quantify via the [tiered cascade](#three-tier-honest-quantification): a Tier 1 metric if the source has one, else a Tier 2 count of named facts or a Tier 3 state-change.

Use present tense only for a current role's ongoing responsibilities; use **past tense** for completed work. Quantify with US-tech metrics: **p99 / latency, QPS / throughput, SLA / SLO / uptime, A/B lift, DAU/MAU, conversion, retention, cloud cost, revenue / ARR**.

**Weak → strong:**
- ❌ "Responsible for the payments service."
- ✅ "Architected the idempotent payments ledger in Go, sustaining 50k+ QPS at 99.99% uptime."

---

## US Action-Verb Bank

| Category | Verbs |
|----------|-------|
| **Built / Shipped** | Built, Architected, Designed, Developed, Engineered, Implemented, Shipped, Launched, Delivered, Productionized |
| **Led / Owned** | Led, Owned, Drove, Spearheaded, Directed, Coordinated, Championed, Mentored |
| **Improved / Optimized** | Optimized, Improved, Reduced, Cut, Increased, Accelerated, Streamlined, Hardened, Refactored, Scaled |
| **Analyzed / Modeled** (Data/PM) | Analyzed, Modeled, Forecasted, Quantified, Experimented, A/B tested, Measured, Instrumented |
| **Cross-functional / Product** (PM) | Defined, Prioritized, Roadmapped, Aligned, Launched, Validated, Researched, Negotiated |

> Avoid weak openers: *"Worked on," "Helped with," "Responsible for," "Participated in," "Assisted."*

---

## Before / After Examples

### Software Engineer (SWE)
**Before:**
```
- Worked on the payments ledger service and improved query performance.
- Helped build APIs for the mobile team.
```
**After:**
```
- Led the payments ledger redesign in Go, cutting p99 latency 42% (180ms → 105ms) at 50k+ QPS.
- Built 12 gRPC APIs for the mobile team, reducing client error rate from 2.1% to 0.3% and supporting 30M+ MAU.
```
> If the source had no numbers: `Led the payments ledger redesign in Go, cutting p99 latency [add before → after or %] at [add QPS].`

### Product Manager (PM)
**Before:**
```
- Responsible for the checkout product.
- Worked with engineering and design to ship features.
```
**After:**
```
- Drove the checkout redesign across eng/design/DS; A/B test lifted conversion 8% (95% CI), +$1.2M ARR.
- Prioritized a 6-engineer roadmap using RICE, shipping 9 experiments/quarter and raising activation 14%.
```
> If outcome unknown: `Drove the checkout redesign; A/B test lifted conversion [add % and CI], [add revenue impact].`

### Data Scientist (Data)
**Before:**
```
- Built models for user churn.
- Did analysis to help the growth team.
```
**After:**
```
- Built a gradient-boosted churn model (Python, XGBoost) at AUC 0.87, cutting 90-day churn 11% via targeted retention.
- Designed and analyzed 20+ growth experiments (causal inference, Python/SQL), informing roadmap decisions worth [add $ / DAU impact].
```
> If lift unknown: `Built a churn model (Python, XGBoost) at [add AUC], cutting 90-day churn [add %].`

---

## Duty → Outcome Rewrite Bank

A reusable, growing library of "duty description → outcome-oriented" pairs, organized by role. Each "after" uses **only facts present in its "before"** — missing magnitudes become scope/state-change (Tier 2-3) or a `[placeholder]`, **never an invented number.**

### SWE — state-change, no fake number (Tier 3)
- **Before:** Responsible for the nightly data reconciliation job.
- **After:** Moved reconciliation from a manual Excel process to a scheduled job, eliminating month-end backlog.
- *Why:* the source has no numbers, but "manual → automated" and "month-end backlog" are state-changes the source implies. Don't invent "saved X hours."

### SWE — scope from source counts (Tier 2)
- **Before:** Built APIs for the mobile team and worked across a few services.
- **After:** Built 12 gRPC APIs across 3 service domains, standardizing the mobile team's request layer.
- *Why:* "12 APIs" and "3 domains" are counts of things the source already names — bookkeeping, not invention. Don't add "30M MAU" if it isn't there.

### PM — positioning + RICE, lift flagged (Tier 2 + Tier 4)
- **Before:** Strong communicator, detail-oriented, owned the checkout product and drove cross-functional work.
- **After:** Drove the checkout redesign across eng/design/DS; prioritized a 6-engineer roadmap with RICE, shipping 9 experiments/quarter. A/B test lifted conversion `[add % and CI]`.
- *Why:* soft skills deleted; replaced with positioning + countable facts (6 engineers, 9 experiments from the source). The genuinely-missing conversion lift stays a placeholder.

### DS — scope/proxy when AUC unknown (Tier 2-3 + Tier 4)
- **Before:** Built churn models and ran experiments for the growth team.
- **After:** Built a gradient-boosted churn model (Python, XGBoost) and ran 20+ growth experiments via causal inference; model AUC `[add AUC]`, churn impact `[add %]`.
- *Why:* "XGBoost," "20+ experiments," and "causal inference" come straight from the source (method + count); the AUC and churn magnitudes are hard numbers the source lacks, so they stay placeholders — not guessed.

> Usage: first use the [So-What Gate](#the-so-what-gate) to decide whether the "before" can be saved (any outcome/scope/method?), then use the [tiered cascade](#three-tier-honest-quantification) to set the "after" quantification tier.

---

## Callback-Ready Final Checklist

Before delivery, self-verify each item (check or fix):

- ☐ Headline declares target role + level, ≤15 words
- ☐ Summary = years + focus + ≥1 quantified/scope win + domain, zero soft-skill filler
- ☐ Every role's bullet #1 is its strongest result
- ☐ Each bullet passes the So-What gate (outcome / scope / differentiated method, else deleted)
- ☐ Quantification tiering applied (Tier 1 → 2 → 3 → placeholder)
- ☐ No fabrication — every number traces to the source
- ☐ JD keywords front-loaded (Summary + each role's bullet #1)
- ☐ Arc is visible — promotions shown, scope escalates across roles
- ☐ Risk framing applied (no overclaiming, no exposed weak spots)
- ☐ Length budget respected (1 page < 10 yrs) and ATS-safe

---

## Common Problems & Fixes

| Problem | Cause | Fix |
|---------|-------|-----|
| Deleted substantive content | Cut bullets that had an outcome/scope/method as if they were filler; merged distinct roles | Apply the anti-deletion guard — protect substance, delete only pure-duty filler; keep roles distinct. (A short, high-signal resume is the goal, not a problem.) |
| Duplicate content across sections | Experience and Projects repeat the same work | Experience = ownership/results; Projects = technical build detail |
| No quantified results | Source lacked metrics | Walk the [tiered cascade](#three-tier-honest-quantification): count named facts (Tier 2) or state the change (Tier 3) first; placeholder only the genuinely-missing hard number; never invent a magnitude |
| Missing JD keywords | JD not woven in | Extract hard skills/role nouns from JD; place in Skills + real bullets, no stuffing |
| Personal info present | China-format source | **Delete** photo/age/gender/marital status/nationality/political affiliation (keep only a work-auth line if the JD requires it) |
| `【】` brackets in output | Carried over from base prompt | Replace with `[ ]` square-bracket placeholders |
| Multi-column / table layout | Designed for visual appeal | Convert to single-column ATS-safe text |
