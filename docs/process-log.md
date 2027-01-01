# Process log

These working notes do not count automatically as official entries. Use the [official template](https://yai.sg/kit/YAI-Process-Log-Template.pdf) privately and follow the [submission checklist](competition-requirements.md).

| Part | What the team should capture |
| --- | --- |
| A · pp. 1–2 | Team code privately, division, quest, one-sentence project and registered display names. Update all AI tools including discarded trials, models and tasks, helper roles and contributions, third-party sources and use. |
| B · pp. 3–4 | At least five dated key tables. Record contributors, goal, idea origin, AI task and reason, expectation, input, output, student choice and rationale, checks, changes, surprises and help. Add evidence where possible. Keep original outputs privately. Short session notes are optional. |
| C · p. 6 | Once at the end, answer C1 together about what you did and what you wish you had done. |
| D · pp. 7–10 | Each student completes all sections independently in their own words. Required and unscored. |

## Working notes

While working, capture the actual date, contributor, question, alternatives considered, AI tools and models used, what each student decided, evidence or file links, observed outcome and next step. Keep failed attempts. Record only work that occurred.

For this setup, Codex assisted with repository inspection, documentation drafting and initial source lookup. Students should record their own review separately when it happens. Keep private material and personal details outside Git.

## 15 December 2026 · Roadmap and documentation review

Codex expanded the roadmap after PR #1 merged, checked task IDs and local links, and consolidated the source register and log under docs. The team still needs to assign leads and review the proposed dates. No agent experiments ran.

## 15 December 2026 · Conversation and requirements review

Codex reviewed seven project chats, including shared branch history, against GitHub and the University Quest summary. Some older attachments were unavailable. The scope approval on main superseded the draft references. The review identified missing external challenges and a missing plain-model comparison. Codex updated the roadmap, checklist and development guidance after user approval. The next review should check subsequent chat changes and the private team brief. No testers have been recorded and no scores were generated.

## 15 December 2026 · Task 02.1 research draft

Codex checked the project chat previews and updated planning handover against merged PR #2. The handover supplied research leads only. Codex checked the 2023–2025 reports, parliamentary evidence, payslip guidance and TADM materials, then drafted [problem validation](problem-validation.md) and updated the [source register](sources.md). The review separates salary claims from wider employment disputes and identifies why filed claims cannot quantify undetected errors. The January example is illustrative. Student review and Git approval are pending.

## 15 December 2026 · Task 02.2

Codex reviewed the available discussions and main after PR #3. The roadmap keeps Stage 02 open. Codex prepared the [02.2 comparison](research/existing-solutions-analysis.md) and synthetic records. The MOM calculator returned S$180 for ten hours and S$108 for six. Different overtime periods rule out direct subtraction. ShiftWallet advertises delayed items, narrowing the proposed differentiation. Other tools were reviewed through publications only. Student review is pending. No formal agent tests ran.

## 15 December 2026 · Task 02.3 preparation

Codex checked the seven project chat previews. No new decision was apparent from the previews. PR #3 merged and the teammate's 02.2 PR was open. Codex compared the University summary, rules, FAQ, judging and resources pages with the official submission and log PDFs. The form labels University proof optional, but both members must provide it. The resulting checklist and testing procedure await team review. Registration, private brief and tester availability remain unverified. No invitations or test runs occurred.

## 15 December 2026 · Review after PR #4 merged

Codex checked the ten linked sources and recalculated the two recorded MOM observations from synthetic inputs. At S$18 per hour the ten-hour and six-hour amounts are S$180 and S$108. The possible S$72 difference applies only to aligned case A under K1 assumptions. B lacks matching overtime dates and C lacks coverage evidence. This was an arithmetic and document review, not a fresh live calculator run or student sign-off.

Keep the novelty claim narrow. ShiftWallet advertises deferred pay handling. Test whether linking each finding to Singapore guidance and period-specific evidence adds value over a spreadsheet check. Use MOM and legislation for eligibility, since a vendor description alone cannot establish statutory coverage. The published examples are unsuitable as unseen cases.

## 15 December 2026 · Stage 02 review after PR #5

Codex linked the two research reports and clarified the synthetic [overtime log](research/timesheet.csv). Requested hours alone cannot establish hours worked. The revised fixture explicitly covers all January overtime. Independent arithmetic using worked hours reproduced S$180 and S$108. The S$72 comparison requires matching periods and known coverage. No new live calculator or agent run took place.

Codex cross-checked the [University summary](https://yai.sg/university/ai-agents/), [rules](https://yai.sg/rules/) and [judging criteria](https://yai.sg/judging/). The submission and process log PDFs were unavailable for a fresh check. Retain the prior references and verify the form and template privately. Student review, registration, private brief and tester confirmations remain outstanding.

## 16 December 2026 · 04.1 local prototype

The team reported mutual research review, registration and submission access. Codex built the [synthetic prototype](platform-poc.md). Local inference read 2288 and an altered 1976. Twelve backend checks and TypeScript passed. Browser checks showed a possible S$72 difference, a period mismatch and missing eligibility. Formal evaluation and external testing remain pending.

### 16 December 2026 · Platform decision review

Compared the original and branched project discussions with main at 4c22bf1. Neither fixed a competing model. The requester selected the custom path. See [platform selection](decision-log.md#platform-selection) for sources and outstanding cloud checks. Codex added a source-text conflict check and pinned the opt-in model. All 16 backend checks passed, including local inference and simulated cloud success, truncation and throttling. Dependency checks, frontend production build and TypeScript passed. No live cloud call, formal evaluation or verified public deployment. A shared offline sample does not count as an external challenge.

## 17 December 2026 · 04.2 specification draft

Codex drafted the [agent specification](agent-specification.md) against scope v1.0, the [University brief](https://yai.sg/university/ai-agents/) and the linked MOM guidance. The visible project conversation and older shared snapshot did not establish a newer guardrail decision. The teammate's live branch conversation was unavailable. Three local model scenario checks passed for aligned OT, a period mismatch and unknown coverage. These only exercise the existing prototype. The wider workflow is a design target. B should review the proposed rules, revise reasons and map each to a test ID. Both students should review the combined page before closing C04.

## 18 December 2026 · 04.3 guardrail design

The requester took on the guardrail draft. Codex checked the open PR at 846c3ee and used the proposed v1.1 scope. The earlier shared chat snapshot predates this work and no live teammate sign-off was inferred. The [one-page design](agent-specification.md) maps 15 rules to 20 candidate cases, including eight tricks. The [review guide](guardrail-checks.md) separates these from 15 engineering checks. The difference between missing proof and missing inputs is explicit for all worker groups. The PDF was inspected at one page. The mappings and sample arithmetic were checked and 16 existing backend tests passed. No formal trials, student approval or new runtime protections are claimed. Both students should review T01 and T08 together before closing C04.

## 21 December 2026 · 04.3 revision and prototype checks

Codex compared the local design with PR #9 at 846c3ee and aligned the 04.1 wording with the merged PR #10. The latest available project chat snapshot did not establish teammate review. The revised design identifies G01–G15, 20 proposed scenarios and 25 engineering checks. The review order now covers concurrent risks, corrections, disputed payments and user pressure. The one-page PDF and ID coverage were checked. The prototype now limits validation responses, rejects conflicting template values before inference, checks selected fixture data and withholds invalid model text. The local backend suite passed 59 development tests, including 43 added checks. No formal model scores, user trials, or production readiness are claimed. Joint review and the Phase 06 freeze remain open.

## 21 December 2026 · Employee MVP scope review

The requester chose full-time monthly-rated and part-time employee pay for the MVP and deferred freelance fees. Codex revised the draft scope, specification and public test mappings. T07 covers partial evidence for basic pay. T08 checks withdrawal of a part-time OT result after a comparator is corrected. Joint review and formal evaluation remain pending.

## 21 December 2026 · Employee guardrail review

At the requester's direction, Codex revised T10 and T18 as employee basic-pay scenarios, extended E22 with a part-time application check and linked T08 to G15. These are proposed checks awaiting team review and execution.

## 21 December 2026 · Stage 04 closed

The requester reported both students completed the joint design review, including T01 and T08. T01 flags a possible S$72 gap for review. In T08, withdrawing the unsupported S$66 extra pay preserves S$48 of independently supported regular pay. Codex prepared a one-page specification and checked rule mappings. C04 records design approval only. The live part-time walkthrough, remaining application safeguards and formal evaluation are pending. Stage 05 is next.

## 21 December 2026 · Stage 05 rule and evidence package

The requester asked Codex to prepare both tasks against approved scope v1.1 at f836265. Codex checked the MOM pages in the [source register](sources.md#stage-05-source-register), mapped evidence to components and prepared standalone decimal calculations and development checks. SSO historical versions were subsequently checked for December 2025 and January 2026. See the source register for the section 26 change and weekly part-time review. The team decision in PR #13 governs scope. No newer private discussion or independent student sign-off is assumed.

The January OT cross-check gives +72 SGD by two arithmetic paths and the recorded calculator outputs. An unmatched OT period withholds the difference. A withdrawn part-time comparator preserves 48 regular pay and clears 66 extra pay and the combined amount. These are development checks. The second student's independent review, model integration, live application walkthrough and formal evaluation remain separate.

Stage 05 follow-up added weekly part-time tiers, daily reconciliation and a separate rate-basis review result. The reference calculator withholds a single gap when displayed formula and MOM amounts disagree. Synthetic regression checks cover missing data, duplicate dates, corrections and conflicting tiers. Application integration and independent review remain open.
29 December 2026: Codex corrected the single-nine-hour-day weekly example to S$66 extra and S$306 total, added explicit confirmed-absence comparator handling and regression checks. Independent review and application integration remain pending. New private project conversations were unavailable in this session.
Validation: 76 reference-calculator tests passed using the installed Python interpreter. The documentation diff passed the whitespace check. The guarded reconciliation covers matching extra-hour counts with daily premium hours at least as high as weekly premium hours; other overlaps still defer for review.
