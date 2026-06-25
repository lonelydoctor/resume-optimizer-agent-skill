# Six-Dimension Scoring Framework (US Tech Edition)

## Overview
This document specifies the six-dimension scoring framework used to evaluate resumes for the **US tech market** (software engineering, product management, and data roles). It is the English (`en-US`) counterpart to the China-market `scoring-framework.md`. The dimension keys, 0-100 scale, weights, and the fresh-grad reweighting mechanism are intentionally identical to the base framework so the existing `scripts/generate_visual_report.py` (run with `--language en`) renders this version unchanged. Only the **signals** that drive each score are localized to US tech hiring norms (2025-2026).

## Scoring Disclaimer (state this honestly to the user)

To avoid misleading users, the six-dimension scores and ATS analysis must be understood and presented under the following terms:

1. **The six-dimension score is an LLM heuristic estimate, not a deterministic measurement.** Scores are the model's subjective judgment of the resume against this framework. There is **no ground-truth answer**. Running the same resume multiple times may produce **minor variation** (typically a few points), which is normal and does not mean the resume itself changed.
2. **Scores have no causal link to getting hired.** A high score does not guarantee an interview or offer; a low score does not guarantee rejection. The score only reflects "how clearly, completely, and relevantly the resume presents itself under this framework." It is a **preparation aid**, not a hiring prediction.
3. **"ATS keyword analysis" is a keyword-coverage estimate against the provided job description (JD); it is not a connection to any real ATS.** This skill does not connect to or simulate **Workday, Greenhouse, Lever, Ashby, iCIMS, Taleo, or any other applicant tracking system**. The "coverage / risk level" is only an estimate from comparing resume text to the user's JD. Real company ATS rules vary and are not public; do not treat this score as a definitive verdict on whether the resume "passes ATS."
4. **Presentation requirement.** When mentioning scores or ATS in the chat-area report, avoid absolute phrasing such as "guaranteed to pass" or "will definitely be screened in." Use "reference," "estimate," or "suggested" instead.

## How to weight the dimensions when forming the overall read (R-weights)

The six dimension keys, the 0-100 scale, and the weight formula below are unchanged. But when forming the **overall impression**, read them with the priority below — do not treat the six as six equal shares:

- **Three decisive inputs (look at these first):**
  - **Job Fit (job_fit) — title-first:** whether the title matches decides whether the resume is even in the right pool.
  - **Impact & Achievements (achievement) — outcome-mix:** whether the top-third bullets actually *moved a metric* decides credibility.
  - **Readability (readability) — parse-safety:** whether it can be scanned and machine-parsed decides whether the first two ever get seen.
- **Three tie-breakers:** Completeness, Stability, and Endorsement & Potential. They separate two resumes that are otherwise close, but should not drive the overall judgment on their own.

**Report scores in 5-POINT BANDS:** give 75, 80, 85 — never 73.45 or 78. This honors the "minor variation / a few points" disclaimer above: treat a score as an interval anchor, not a measurement reading. The overall formula is still computed as usual; only the *presented* number is rounded to the nearest 5.

## Contents
- [Score Levels](#score-levels)
- [The Six Dimensions](#the-six-dimensions)
  - [1. Job Fit (job_fit)](#1-job-fit-job_fit)
  - [2. Completeness (completeness)](#2-completeness-completeness)
  - [3. Readability (readability)](#3-readability-readability)
  - [4. Impact & Achievements (achievement)](#4-impact--achievements-achievement)
  - [5. Stability (stability)](#5-stability-stability)
  - [6. Endorsement & Potential (endorsement)](#6-endorsement--potential-endorsement)
- [Scoring Weights](#scoring-weights)
- [Persona Reweighting (New-Grad Correction Switch)](#persona-reweighting-new-grad-correction-switch)
- [Worked Examples](#worked-examples)

## Score Levels

### Overall range and level mapping

| Level | Range | Meaning | Application advice |
|-------|-------|---------|--------------------|
| A | 85-100 | Excellent, ready to submit | High quality; apply to target roles as-is |
| B | 70-84 | Good, minor edits then submit | Solid overall; small optimizations remain, safe to apply |
| C | 55-69 | Fair, focused rework needed | Clear issues; revise the priorities before applying |
| D | < 55 | Weak, do not submit yet | Quality too low; rebuild the resume |

### Level label colors
- A: green label, "ready to submit"
- B: blue label, "minor edits then submit"
- C: orange label, "focused rework needed"
- D: red label, "do not submit yet"

## The Six Dimensions

### 1. Job Fit (job_fit)

#### What it measures (read it as *position-weighted*, not flat keyword coverage)
job_fit is not "what fraction of JD words appear somewhere in the resume." The same keyword carries very different weight in the **title** versus buried in a skills list. Judge it with the **weighting below** (these weights are where to put your attention, not a separate formula):

| Weighted input | Weight | What to look at |
|----------------|--------|-----------------|
| **title_match** | **40%** | The resume's header title / objective vs the JD's target title — same role family or not |
| **top-third keyword_match** | **30%** | Whether the JD's core hard skills and role nouns appear in the **top third** of the resume (most recent role, first screen) |
| **full-resume coverage** | **20%** | Overall JD-keyword hits across the whole resume (including later sections) |
| **skills-section** | **10%** | Whether they appear in the Skills block — lowest weight; listing without backing experience is not a strong match |

Intuition: title match plus top-third hits are the backbone of job_fit; full-text coverage and the skills list only reinforce it. A resume that "stuffs the skills section with keywords but has an off-target title and first screen" should not score high on job_fit.

**HARD ANCHOR:** when the JD's target title and the resume's header title are **non-adjacent** (e.g., JD says "Backend Engineer" while the header is a generic "Software Developer / Software Engineer"), **cap job_fit at 70 regardless of how high coverage is.** A non-matching title is a hard "wrong pool" signal that keyword-stuffing cannot compensate for. Adjacent same-family titles (e.g., "Backend Engineer" ↔ "Server-side Engineer") are not subject to this anchor.

#### Scoring bands (read via the position-weighting above — do not fall back to average coverage)

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Full match | Title in same family and top-third hits core terms; projects highly relevant; industry-standard phrasing; clearly targeted |
| 70-89 | Solid match | Title same-family but top-third hits modest; projects reasonably relevant; some JD keywords missing; partially targeted |
| 50-69 | Low match | Title only loosely related, keywords mostly in later sections; weak project relevance; many keywords missing |
| <50 | Mismatch | Title off-target, almost no top-third hits; unrelated projects; almost no keyword match |

> Note: when the HARD ANCHOR fires, treat job_fit as capped at 70 even if the characteristics otherwise fit the 70-89 band.

#### Common problems
1. **Skill mismatch** — Skills section does not match the role. *Example:* applying for a data scientist role with a resume full of design and marketing skills. *Fix:* curate skills relevant to the target role and lead with them.
2. **Irrelevant experience ordered first** — *Example:* applying for a PM role but leading with low-level coding work. *Fix:* select role-relevant work and de-emphasize the rest.
3. **Missing JD keywords** — JD keywords are absent from the resume. *Example:* JD requires "distributed systems" or "experimentation/A/B testing" but neither appears. *Fix:* add the keyword in Skills and naturally inside a real bullet — never keyword-stuff.
4. **Non-standard or dated terminology** — *Example:* "webmaster" instead of "frontend engineer," or "big data" instead of the named stack (Spark, Snowflake, dbt). *Fix:* use current US-tech standard terms.

#### Examples

**High (95):**
```
Target role: Data Scientist
- Skills: Python, SQL, Spark, experimentation/A-B testing, causal inference, ML, Tableau
- Projects: growth experimentation, recommendation ranking, real-time feature store
- Match: full; keyword coverage ~95%
```

**Low (40):**
```
Target role: Data Scientist
- Skills: UI design, interaction design, Figma
- Projects: interface design, UX polish
- Match: unrelated; keyword coverage ~5%
```

**Position-weighting before→after (title hard-anchor):**
```
JD target title: Backend Engineer

before (capped at 70):
- Header title: "Software Developer" (generic, non-adjacent to the JD title)
- Skills block packed with: Go, MySQL, Redis, microservices, Kafka… (coverage looks high)
- Verdict: title off-target → HARD ANCHOR fires, job_fit capped at 70; keyword stuffing does not lift it

after (cap released):
- Header title changed to: "Backend Engineer / Server-side Engineer" (same family as JD)
- Top-third (most recent role) now surfaces "high-throughput backend services," "Kafka pipelines"
- Verdict: same-family title + top-third hits core terms → job_fit can reach 85+
```
The jump from 70 to 85 is not new skills — it is moving the matching signal into the two high-weight positions: **title and top third.**

---

### 2. Completeness (completeness)

#### What it measures
- Whether required sections are present (contact, summary, skills, experience, projects, education)
- Whether information is missing or blank
- Whether key facts (dates, titles, employer, scope) are present

#### Scoring bands

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Very complete | All required sections present; detailed, no gaps; contact line complete; dates explicit |
| 70-89 | Mostly complete | Sections present; some details missing; contact mostly complete; some dates missing |
| 50-69 | Incomplete | Missing key sections; notable gaps; incomplete contact; partial dates |
| <50 | Severely incomplete | Several required sections missing; large gaps; no contact; no dates |

#### Required-section checklist (US tech)
1. **Contact** (required): Name; City, ST; email; phone; `linkedin.com/in/…`. GitHub is expected for SWE/Data; portfolio optional for PM. **Do not include** photo, age, date of birth, gender, marital status, or nationality (see the rewrite prompt's hard rules).
2. **Summary** (optional but recommended): 2-3 lines on focus, years, and one signature win.
3. **Skills** (required): grouped — Languages / Frameworks / Data & Infra / Tools / Cloud.
4. **Experience** (required): company, title, location, dates (MMM YYYY), 3-6 quantified bullets per role.
5. **Projects** (recommended; can lead for new-grads): name, stack, 2-4 outcome bullets, link if public.
6. **Education** (required): school, degree, field, graduation date; GPA optional (lead with it only if strong and early-career).

#### Common problems
1. **Missing contact channel** — no email or phone. Severity P0 (recruiter cannot reach the candidate). Fix: add email + phone + LinkedIn.
2. **Missing education** — Severity P0. Fix: add complete education.
3. **Empty experience** — Severity P1. Fix: add experience, or for new-grads, lead with internships/projects (see persona switch).
4. **Incomplete dates** — missing or inconsistent date format. Severity P2. Fix: normalize to `MMM YYYY` (e.g., Jun 2021).

---

### 3. Readability (readability)

#### What it measures: scan-survivability + parse-safety (NOT aesthetics)
readability scores whether the resume can be **seen in a 6-second scan** and **parsed correctly by a machine** — it does **not** score "how pretty the layout is." A beautiful template that fails the two checks below still scores low. Two parts:

**① scan_test** — can each of the five facts below be located **without hunting** (each missing one: −15)?
- name;
- title + company;
- dates;
- the **first bullet of the most recent role**;
- education.

**② parse_safety** — any of the following breaks machine parsing; if any is present, **cap readability at 60 and flag P1**:
- multi-column layout;
- tables;
- text-boxes;
- contact info in the header/footer;
- key information carried in images.

#### Scoring bands (read via scan_test + parse_safety)

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Very efficient | All five facts locatable at a glance (full scan_test); single-column plain text, parse-safe; concise bullets, accurate phrasing |
| 70-89 | Mostly efficient | One or two facts take a slight look; no parse-safety break; some bullets too long |
| 50-69 | Mediocre | Several facts require hunting; disorganized; unclear phrasing |
| <50 | Inefficient | Scattered info, cannot scan quickly; vague phrasing |

> Cap rule: if any parse_safety item is present, readability is capped at 60 and flagged P1, no matter how smooth the scan.

#### Readability principles (US tech)
1. **6-second scan:** name, contact, target role/title, top skills, and most recent role should register in the first read.
2. **Single column, ATS-safe:** no tables, text boxes, multi-column layouts, headers/footers, images, or icons that break ATS parsing.
3. **One line per bullet** where possible; start every bullet with a strong action verb.
4. **Reverse-chronological** order for experience and projects (most recent first).
5. **Consistent hierarchy:** clear section headers; consistent date and title formatting.

#### Common problems
1. **Bullets too long** — over two lines. Severity P1. Fix: split; one idea per bullet.
2. **Scattered information** — same category in multiple places. Fix: consolidate into one Skills block.
3. **ATS-breaking layout** — two columns, tables, or graphics. Severity P1. Fix: convert to single-column plain text.
4. **Key facts buried** — Severity P1. Fix: front-load the strongest, most recent, most quantified content.

---

### 4. Impact & Achievements (achievement)

#### What it measures: tag each bullet for the "so what" (outcome vs scope)
achievement is not "are there numbers" — it is "does this bullet state a **result**, or only what was **done / how big** it was." Tag every bullet:

- **OUTCOME (rewarded):** a **metric was moved** — "conversion +20%," "p99 180ms → 105ms," "DAU 1.0M → 2.4M." This is the hard currency of achievement.
- **SCOPE (neutral):** size/range only, no result — "owned a service for tens of millions of users," "led a 100-person org," "managed 8 product lines." Scope supports the case but is not itself a result.
- **DUTY (penalized):** "responsible for…," "involved in…," "worked on…" — describes the job, with no action and no result. This is the weakest class and should cost points.

#### Scoring bands (driven by the tag mix of the top-third bullets)

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Strong proof | **Top-third bullets are OUTCOME-led** (this is the hard requirement for an A); scope explicit; results verifiable; outcomes concrete |
| 70-89 | Adequate proof | Mix of OUTCOME and SCOPE; overall impact present; partly verifiable; outcomes mostly clear |
| 50-69 | Mediocre proof | Mostly SCOPE/DUTY, few results; generic descriptions; hard to verify; vague outcomes |
| <50 | Weak proof | Almost all DUTY; no stated impact; unverifiable; no concrete results |

**Hard requirement for A (90+):** the top-third bullets must be OUTCOME-led. A resume that is **all SCOPE** (size is stated everywhere but no metric moves) **caps around 75** — large scope only proves "did big things," not "achieved something."

#### Achievement SUB-CHECK: reward honest Tier-2 / Tier-3 quantification (do not under-score rewrite drafts)
Not every bullet can offer "metric moved by X%" (Tier-1). When Tier-1 is unavailable, the two honest forms below are **legitimate and should score positively** — do not treat them as DUTY just because there is no percentage:

- **Tier-2 scope counts:** verifiable volume/frequency — "shipped 8 iterations," "served 50k+ QPS," "covered 30M users," "processed 2 TB/week."
- **Tier-3 state-changes:** no number, but a real **from-nothing-to-something / manual-to-automated / A-to-B** change — "moved releases from manual scripts to CI automation," "split the monolith into 3 services."

Purpose of this sub-check: when a rewrite draft follows the **no-fabrication** rule and can only land at Tier-2/Tier-3, this dimension **must not punish that honesty.** Tier-1 > Tier-2 > Tier-3 still has a gradient, but all three score positively, and any of them beats a bare DUTY bullet.

#### Quantification principles (use US-tech metrics)
1. **Performance & reliability:** p50/p95/**p99 latency**, throughput / **QPS**, **SLA / SLO**, uptime, error-rate reduction.
2. **Product & growth:** **DAU/MAU/WAU**, retention, activation, conversion, **A/B test lift**, NPS.
3. **Scale & cost:** users served, requests/day, data volume (TB/PB), **cloud cost reduction ($/%)**, infra savings.
4. **Business:** revenue, ARR, pipeline influenced, GMV.

#### Impact dimensions
- **Business impact:** revenue, conversion, cost.
- **Technical impact:** latency, throughput, reliability, build/deploy time.
- **Team/leadership impact:** people mentored, team led, cross-functional partners (eng/design/PM/DS).
- **User impact:** users reached, satisfaction, retention.

#### Common problems
1. **No numbers** — *"Worked on payments."* Fix: *"Led the payments ledger redesign in Go, cutting p99 latency 42% (180ms → 105ms) at 50k+ QPS."*
2. **Vague outcome** — *"Improved UX."* Fix: *"Ran an A/B test on the checkout flow, lifting conversion 8% (95% CI), +$1.2M ARR."*
3. **Unverifiable** — *"Drove growth."* Fix: *"Grew DAU from 1.0M to 2.4M over two quarters via a referral loop and onboarding rework."*
4. **Scope unstated** — *"Improved conversion."* Fix: *"Improved checkout conversion 20%, monitored across 30M+ monthly users."*

> **Critical (carries over from the base framework):** never fabricate metrics. If the original resume lacks a number, write a placeholder `[like this]` (see the rewrite prompt) and ask the user — do not invent p99, QPS, DAU, revenue, or any figure.

---

### 5. Stability (stability)

> **US-tech localization — read first.** US tech hiring does **not** stigmatize job changes the way some other markets do. **2-3 year tenures are normal and healthy** and must **not** be penalized. There is no "job-hopping stigma" here. Average tenure at large US tech companies is often under three years, and switching companies is a standard, expected way to grow scope and compensation. Score this dimension generously; reserve point deductions for a genuine, unexplained pattern of very short stints.

#### What it measures
- Whether tenures are reasonable **for US tech** (2-3 years is fine; longer is fine; promotions within a company are a plus)
- Whether there is **serial sub-1-year hopping with no narrative** (the only real risk signal)
- Whether the career path has a coherent direction

#### Scoring bands

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Very stable | Tenures reasonable for US tech (incl. 2-3 yr stints); clear trajectory; promotions or growing scope |
| 70-89 | Mostly stable | Reasonable tenures; at most one short stint that a one-line note would explain |
| 50-69 | Some concern | Multiple sub-1-year roles with no context |
| <50 | Concern | Serial sub-1-year hopping (3+) with no narrative at all |

#### Tenure guidance (US tech)
- **Normal / healthy:** 2-3 years per role is standard and **not** a deduction. Anything >= ~1.5 years is unremarkable.
- **Worth a brief note (not a penalty by itself):** a single sub-1-year role. A short, neutral reason resolves it.
- **Real risk signal:** **3 or more** roles under ~1 year **with no explanatory narrative**. Even here, legitimate causes are common and should be read charitably.

#### Legitimate, non-penalized reasons for short stints (US tech)
- **Layoffs / RIFs** (extremely common in 2022-2025 across US tech) — never penalize.
- **Startup shutdown, acqui-hire, or pivot.**
- **Contract / fixed-term / consulting roles** that were short by design.
- **Internship → return-offer → full-time** transitions (early career).
- **Visa / relocation** transitions.

#### Common problems
1. **Serial sub-1-yr hopping, no context** — 3+ roles under a year with zero narrative. Severity P1. Fix: add a one-line neutral note (e.g., "company acquired," "role was a 6-month contract") where true; otherwise group contract roles under one "Contract Engineer" heading.
2. **Most recent role very short with no reason** — Severity P2. Fix: note the cause only if it was a layoff/contract/shutdown; otherwise leave it — short does not mean bad.
3. **Incoherent path** — unrelated role jumps with no connective thread. Fix: surface the transferable through-line (e.g., the data/ML skills that carried across roles).

> **Do not** import any job-change stigma. Do **not** deduct for 2-3 year tenures, for changing companies to grow, or for a layoff. Those are normal US-tech career facts.

---

### 6. Endorsement & Potential (endorsement)

#### What it measures
- Recognizable **company** signals
- Recognizable **product-scale** signals
- Recognizable **open-source / community** signals
- Recognizable **education** signals (early-career weighted)
- Strength of collaborators and transferable ability/potential

#### Scoring bands

| Range | Label | Characteristics |
|-------|-------|-----------------|
| 90-100 | Strong endorsement | Brand-name employer(s) or unicorn; large product scale; notable OSS; top-CS school; clear influence and transferable skill |
| 70-89 | Adequate endorsement | Some recognizable signal across company/scale/OSS/school; clear impact |
| 50-69 | Weak endorsement | Few recognizable signals; modest scope; unclear influence |
| <50 | No endorsement | No recognizable company/scale/OSS/school signal; no stated influence |

#### US-tech endorsement signals (replaces all China-market signals)
1. **Company signal:**
   - **FAANG / MAANG** — Meta, Apple, Amazon, Netflix, Google, Microsoft.
   - **Well-known unicorns / high-signal scale-ups** — e.g., Stripe, Databricks, OpenAI, Anthropic, Snowflake, Airbnb, Uber, Coinbase, Plaid, Ramp, Figma, Notion, Datadog, Nvidia. (Illustrative, not exhaustive — judge by industry recognition and scale.)
2. **Product-scale signal:** large, verifiable scale — users/DAU/MAU, **QPS/throughput**, requests/day, data volume, revenue/ARR, GMV. Scale can substitute for brand name (e.g., "service at 50k+ QPS serving 30M+ users").
3. **Open-source / community signal:** widely-used OSS contributions with **adoption evidence — GitHub stars, downloads (npm/PyPI), production adoption**, maintainer status, or a notable conference talk (e.g., KubeCon, PyCon, re:Invent, Strange Loop).
4. **Education signal (weighted for early-career):** top US CS programs — **MIT, Stanford, CMU, UC Berkeley, UIUC, Georgia Tech** (and peers such as UW, Caltech, Princeton, UT Austin, U-Michigan, Cornell). For experienced candidates, company and scale signals dominate over school.
5. **Collaborator / scope signal:** worked with strong teams, reported scope, cross-functional leadership (eng/design/PM/DS), or mentorship.

> **Deleted entirely:** any political-affiliation / `政治面貌`-type field has **no place** on a US resume and is removed — never scored, never requested, never surfaced.

#### Two tiers: SCORED vs ACKNOWLEDGED-NOT-SCORED
Not everything that "sounds good" earns points. Split endorsement into two tiers and only score the **verifiable, externally-recognized** Tier-1; Tier-0 is fine to keep on the resume but **does not lift the endorsement score.**

**Tier-1 — SCORED** (these are the five signals listed above):
1. **Brand employer** — FAANG/MAANG, unicorns, category leaders.
2. **Scale numbers** — verifiable DAU/QPS/GMV, requests/day, revenue/ARR.
3. **OSS with adoption** — stars, downloads, production adoption, maintainer status.
4. **School tier (early-career only)** — top-CS programs matter for early-career; for experienced candidates company and scale dominate.
5. **Named-venue talks** — a talk at a *named* conference (KubeCon, PyCon, re:Invent, Strange Loop), not a generic "gave talks."

**Tier-0 — ACKNOWLEDGED, NOT SCORED:**
- **Tech blog** (when there is no reach/adoption data);
- **self-described soft skills** ("strong communicator," "fast learner");
- **non-lead IC team size** ("on a 100-person team" ≠ "led 100 people");
- **government / big-name client work with no stated role or scale** — without role/scale it is just a name.

Keep these on the resume if useful, but do not raise endorsement just because they appear.

#### Transferable ability
1. **Technical:** cross-domain skills (system design, distributed systems, ML, data engineering).
2. **Leadership:** project/people leadership, cross-functional delivery.
3. **Product/business:** growth, experimentation, monetization, 0→1 product sense.
4. **Soft skills:** communication, written comms (design docs, RFCs), fast learning.

#### Common problems
1. **No recognizable scale signal** — only small/unknown projects. Severity P2. Fix: surface the *scale and outcome* (users, QPS, revenue), which substitutes for brand recognition.
2. **OSS with no adoption evidence** — Fix: add stars / downloads / production adoption.
3. **Unclear influence** — Severity P1. Fix: state reach (users, revenue, team size).
4. **Transferable skill not surfaced** — Fix: name the core, portable competency.

---

## Scoring Weights

### Default weights (experienced / lateral hires)

| Dimension | Weight | Why |
|-----------|--------|-----|
| Job Fit | 20% | Most important; drives ATS keyword match and recruiter screening |
| Impact & Achievements | 20% | Most important; demonstrates real capability and contribution |
| Completeness | 15% | Baseline; gaps materially hurt the score |
| Readability | 15% | Shapes the recruiter's 6-second first impression |
| Stability | 15% | Long-term fit signal — but **scored generously for US tech** (2-3 yr tenures are normal) |
| Endorsement & Potential | 15% | A boost, not decisive |

### Overall formula
```
overall_score =
  job_fit      * 0.20 +
  achievement  * 0.20 +
  completeness * 0.15 +
  readability  * 0.15 +
  stability    * 0.15 +
  endorsement  * 0.15
```

### Special cases
1. **Missing contact channel:** `overall_score` drops to 0 (P0).
2. **Resume far too short:** `overall_score` capped at 30.
3. **No work experience:** `job_fit` capped at 50 — **applies only to candidates who have a professional history but wrote it off-target; it does NOT apply to new-grads / students** (see the persona switch below).

---

## Persona Reweighting (New-Grad Correction Switch)

### Why this switch exists (it fixes a bug, it is not a new feature)
The default weights (stability 15%, achievement 20%, job_fit 20%) are tuned for candidates with **several years of full-time experience**. Applying them directly to **new-grads / students** causes **systematic under-scoring**:
- New-grads have little or no full-time history, so `stability` is barely applicable yet still carries 15% weight → unearned point loss;
- The "no work experience → job_fit capped at 50" rule artificially pushes the `job_fit` of a new-grad with **highly relevant internships and projects** below 50;
- Result: a candidate with strong internships, projects, and education is dragged down on two fronts and lands at a distorted low score.

This is not a weak resume — it is the **wrong scoring lens for the population**. The fix is **one switch**, not a second scoring system.

### Trigger conditions (when to flip the switch)
Detect a `new_grad` persona when the candidate has **no full-time experience, or very little**. Any one signal (read with context) is enough:
- States "new grad / recent graduate / student / intern," or a graduation year equal to the current or next year;
- No full-time roles — only internships, campus/course projects, or competitions;
- Highest-degree graduation date is at or near the present and total work experience is < 1 year.

Everyone else (experienced / lateral) uses the default weights, unchanged.

### US-tech new-grad signals (what to base the persona on)
Base the new-grad assessment on **US-tech early-career signals — NOT on any country-specific graduate status**:
- **Internships** (especially at FAANG/MAANG or known startups) and **return offers**;
- **Top-CS school** (MIT/Stanford/CMU/Berkeley/UIUC/GaTech and peers);
- **Competitions:** **ICPC, Kaggle (medals/rank), hackathon wins**, Putnam, CTF;
- **Strong projects:** shipped/public projects, OSS contributions with adoption, research/publications.

### Switch effect (new-grad weight profile)
When the switch is on, apply this weight table and the two special rules below. **This is the only difference; everything else in the flow is unchanged.**

| Dimension | Default (experienced) | New-grad | Direction |
|-----------|----------------------|----------|-----------|
| Job Fit (job_fit) | 20% | 18% | Slightly lower; judge by internship/project/coursework relevance, not full-time history |
| Impact & Achievements (achievement) | 20% | 15% | Eased; early-career work is participatory, so quantification is naturally sparser |
| Completeness (completeness) | 15% | 20% | **Strengthened**; education, internships, projects, and skills being present is the new-grad core |
| Readability (readability) | 15% | 15% | Unchanged |
| Stability (stability) | 15% | **5%** | **Heavily de-weighted**; new-grads have no multi-role history and must not lose points for it |
| Endorsement & Potential (endorsement) | 15% | **27%** | **Strengthened**; fill this 27% with the new-grad decisive triad, see below |

(Weights still sum to 100%. In the new-grad profile, `endorsement` also carries "potential / ceiling.")

**Fill the new-grad 27% with the decisive triad** (do not fall back to a vague "sense of potential"):
- **School tier** (top-CS program);
- **Internship brand** (FAANG/MAANG or known startup, including a return offer);
- **Competition rank** (ICPC, Kaggle medal/rank, notable hackathon wins).

All three are Tier-1 scored signals; a new-grad with two of the three, done well, can push endorsement to 85+. Tier-0 items (tech blog, self-described soft skills) are likewise acknowledged-not-scored in the new-grad profile.

The new-grad profile also applies two special rules:
- **Lift the "no work experience → job_fit capped at 50" cap:** score `job_fit` normally from internship + project + coursework relevance to the target role.
- **Missing stability does not cost points:** if the candidate has only internships/projects and no full-time history, give `stability` a neutral score (e.g., 70); do not mark it down for "few roles."

### Implementation & consistency requirements
- This is **one switch:** `persona = new_grad ? new_grad_weights : default_weights`. Do **not** fork a second set of dimension definitions or a second framework — only swap the weight table and the two special rules.
- When the new-grad profile fires, add **one line** to the chat-area diagnostic report: *"Detected a new-grad/student profile; adjusted the weights accordingly (de-weighted stability, strengthened completeness and potential) to avoid the systematic under-scoring that experienced-hire weights cause for new grads."*
- The overall formula is unchanged; substitute the new-grad weights for the default weights.

---

## Worked Examples

### Example 1: High score (Level A) — Senior SWE
**Profile:** Target role Senior Backend Engineer; 6 years; key skills Go, Java, Kubernetes, Kafka, AWS, distributed systems.

**Scores:**
- Job Fit: 95 (skills match senior backend JDs; projects highly relevant)
- Completeness: 90 (all sections; detailed)
- Readability: 85 (clean single-column, scannable)
- Impact & Achievements: 88 (most bullets quantified — p99, QPS)
- Stability: 90 (healthy 2-3 yr tenures, no penalty; one promotion)
- Endorsement & Potential: 82 (unicorn employer + 2k-star OSS, 30M+ users)

**Total:**
```
95*0.20 + 88*0.20 + 90*0.15 + 85*0.15 + 90*0.15 + 82*0.15 = 88.95 → 89
```
**Level:** A

---

### Example 2: Mid score (Level B) — Product Manager
**Profile:** Target role Product Manager; 3 years; key skills product strategy, experimentation/A-B testing, roadmapping, SQL.

**Scores:**
- Job Fit: 78 (mostly matched; some JD keywords missing)
- Completeness: 85 (sections present; some detail missing)
- Readability: 72 (mostly clear; a few long bullets)
- Impact & Achievements: 68 (some quantification; overall impact thin)
- Stability: 80 (reasonable tenures; one short stint, no penalty)
- Endorsement & Potential: 65 (some recognizable product work; modest scale)

**Total:**
```
78*0.20 + 68*0.20 + 85*0.15 + 72*0.15 + 80*0.15 + 65*0.15 = 73.45 → 73
```
**Level:** B

---

### Example 3: New-grad (persona switch ON) — Entry SWE / Data
**Profile:** Recent CS grad; no full-time roles; two internships (one FAANG return offer), strong projects, Kaggle medal. The persona switch fires.

**Scores (signals, not full-time history):**
- Job Fit: 80 (internships + projects map well to entry SWE/Data JDs; the sub-50 cap is lifted)
- Completeness: 82 (education, internships, projects, skills all present)
- Readability: 80 (clean, single-column)
- Impact & Achievements: 70 (internship outcomes partly quantified)
- Stability: 70 (neutral — not penalized for lacking multi-role history)
- Endorsement & Potential: 85 (top-CS school + FAANG internship + Kaggle medal)

**Total (new-grad weights):**
```
80*0.18 + 70*0.15 + 80*0.15 + 70*0.15 + 70*0.05 + 85*0.27 = 79.85 → 80
```
**Level:** B (and the report notes the new-grad reweighting was applied)

> Compare: under default experienced-hire weights, this same candidate would be dragged down by the stability weight and the job_fit-50 cap — landing several points lower for no real reason. That gap is exactly the bug this switch fixes.
