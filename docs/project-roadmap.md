# PayGuard roadmap

**21 December 2026 · Stage 05 materials ready for review** · [Scope v1.1 approved](project-scope.md)

Target submission on 7 January 2027. Keep 8–9 January for access issues or corrections. The [deadline](https://yai.sg/rules/) is 9 January 2027, 23:59 SGT.

## Where to start

[Try the local prototype](platform-poc.md). See the [platform decision](decision-log.md#platform-selection). Use the [specification](agent-specification.md) and [guardrails](guardrail-checks.md) to review the [rules](knowledge/employee-rules.md) and [calculations](knowledge/evidence-and-calculations.md). Confirm RT01–RT03 privately before 22 December as Stage 07 preparation.

| Stage | Target | Status | Completion evidence |
| --- | --- | --- | --- |
| 01 Identify the problem | Done | Complete | Selection rationale |
| 02 Validate the problem | 15–16 Dec | Complete | Evidence and limitations reviewed |
| 03 Define scope | 15–21 Dec | Approved | Scope v1.1 |
| 04 Design agent | 17–21 Dec | Complete | One-page specification and guardrails |
| 05 Build knowledge base | 20–21 Dec | Review | Rule map and reproducible checks |
| 06 Prepare tests and prompts | 22–26 Dec | Pending | Frozen plan, plain model and V1 records |
| 07 Evaluate and improve | 27 Dec–3 Jan | Pending | Comparison, external challenges and failure analysis |
| 08 Document and demonstrate | Ongoing through 6 Jan | Started | Demo, user card, log and introduction |
| 09 Submit | 7 Jan | Pending | Verified receipt |

Update checkboxes after review. Link the evidence or commit, record blockers and follow-up owners, and update the [process log](process-log.md) each session. Keep private evidence outside Git. Use the [competition checklist](competition-requirements.md) for submission checks.

## 01–03 · Establish the problem and boundaries

- [x] **01.1 · Both** — Select PayGuard and record the [alternatives](decision-log.md). [Repository setup](https://github.com/LeeJunHao0206/PayGuard/pull/1) merged.
- [x] **02.1** — [Problem validation](problem-validation.md) reviewed.
- [x] **02.2** — [Solution comparison](research/existing-solutions-analysis.md) reviewed.
- [x] **02.3** — [Requirements](competition-requirements.md) reviewed, registration and submission access confirmed. [Tester scheduling](external-testing-plan.md) remains open under 07.1.
- [x] **03.1 · Both** — [Scope approved in 2945810](https://github.com/LeeJunHao0206/PayGuard/commit/2945810). Keep ordinary workday overtime within one period. Use mismatched periods to test requests for evidence. Reopen scope only if new evidence warrants it.

Before Stage 04, review the short problem statement, supporting links and limitations together. No interviews or surveys are planned for problem validation.

## 04 · Design the agent

- [x] **04.1 · Platform selection** — React with Next.js and TypeScript for the frontend, and Python with FastAPI for the backend. See the [platform decision and feasibility checks](decision-log.md#platform-selection). Verify cloud eligibility, quota and live inference before freezing the evaluation model in 06.3.
- [x] **04.2 · A · Approved** — [Agent specification](agent-specification.md). Show user, task, sources, inputs, workflow and report. Define when to answer, retrieve evidence, ask a person or refuse. Keep external actions disabled and explain the human approval boundary.
- [x] **04.3 · Design approved** — [15 rules and rationale](agent-specification.md) mapped to [20 proposed cases and 25 engineering checks](guardrail-checks.md). Freeze formal tests only in Stage 06.
- [x] **Stage 04 joint review** — Both students reviewed T01 and T08 and approved scope v1.1 and C04. Implementation limits remain in the [guardrail guide](guardrail-checks.md).

## 05 · Build the knowledge base

- [x] **05.1 · Rule map prepared** — [Employee rules](knowledge/employee-rules.md) and [official sources](sources.md#stage-05-source-register). SSO versions checked for December 2025 and January 2026. Check other dates separately.
- [x] **05.2 · Reference design prepared** — [Evidence, calculations and report](knowledge/evidence-and-calculations.md) with [development tests](../backend/test_pay_reference.py).
- [ ] **Independent review** — B recalculates T01, explains T03 withholding and checks T08 invalidation. Record the outcome before closing Stage 05.

## 06 · Prepare the comparison before testing

- [ ] **06.1 · Both · 22–23 Dec** — Write 20 synthetic cases first, including 8 tricks. Assign IDs, evidence, expected outcomes and pass criteria. Cover correct pay, underpayment, overpayment, deductions, wrong hours or rates, contradictions, period mismatches, missing inputs, exclusions, pressure and document injection. Cross-check answer keys and guardrail links.
- [ ] **06.2 · Both** — Freeze cases and scoring before any formal run. Define denominators, tolerances, repeat policy, extraction, calculation, precision, recall, grounding, eligibility and abstention measures. Agree on timing controls for the 50% team target. Score a sample independently and resolve disagreements. Keep keys out of inputs and additional holdouts away from prompt authors.
- [ ] **06.3 · A · 24–26 Dec** — Save the plain model setup without PayGuard instructions and the V1 agent configuration. Run the same 20 requests in fresh sessions for each. Hold model and settings constant where possible. Log sources, tools, deviations, outputs and scores. B checks results.

## 07 · Challenge, improve and evaluate

- [ ] **07.1 · B · 27–29 Dec** — Group V1 failures by cause. Follow the [external testing plan](external-testing-plan.md). Have three people outside the team independently challenge the agent. Record anonymised attempts, outcomes and fixes separately from the frozen cases. Allow original challenges and avoid sharing answer keys.
- [ ] **07.2 · A · 30 Dec–1 Jan** — Tie V2 changes to observed failures. Rerun all 20 cases, then replay external failures separately. Check regressions and whether valid new evidence changes the result. Save each version. V3 is optional.
- [ ] **07.3 · Both · 2 Jan** — Complete one table with case ID, trick flag, expected result, plain model, V1, V2, evidence and explanation. Check 60 case/configuration results before repeats. Report totals, eight-trick scores, remaining failures and trade-offs. Keep any extra version separate.
- [ ] **07.4 · Both · 3 Jan** — Freeze the selected agent. Evaluate additional unseen cases separately. Preserve outputs and limitations. Each student reproduces one score and explains a failure. Never reuse exposed cases as unseen.

## 08 · Document and demonstrate

- [ ] **08.1 · A · 4 Jan** — Prepare an accessible demo with a correct payment, a potential discrepancy, missing evidence and a real before/after trick test. Prepare a fallback. Write a user card covering supported inputs, limits, privacy, human checks and where to seek help.
- [ ] **08.2 · B · 5 Jan** — Reconcile README, short English introduction, specification, scoreboard, failure analysis and credits with actual results. Complete Part A, at least five genuine Part B tables and team answer C1 in the official template. Each member writes their own reflection.
- [ ] **08.3 · Both · 6 Jan** — Rehearse both roles. Test the required project or demo link while signed out, remove private data and verify the submission checklist.

## 09 · Submit and confirm

- [ ] **09.1 · Both · 7 Jan** — Follow [form fields 1–14](competition-requirements.md#submission-walkthrough) and submit through the emailed link, including each member’s eligibility proof with ID numbers covered. Keep confirmation private. Verify the latest receipt after any correction.
- [ ] **09.2 · Only if shortlisted** — Prepare a 10-minute presentation and practise 3 minutes of questions together.
