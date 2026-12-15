# PayGuard project roadmap

**Current phase · Research and validation** | Updated 15 December 2026

**Submission target · 7 January 2027** | [Official deadline](https://yai.sg/rules/) · 9 January 2027, 23:59 SGT

## Start here

1. **Together** — Choose who takes A and B. Review the private brief for P1.2. Keep working on public research if access is pending.
2. **A** — Start P1.3 with the [salary claims data](sources.md). Find a TADM example showing which documents a worker needs and what each establishes.
3. **B** — Start P1.4 with one ordinary working-day overtime example. Identify the employment facts needed before a calculation is possible.
4. **Next meeting** — Swap sources, challenge one assumption each and record unresolved questions in the [decision log](decision-log.md).

### How to track work

Dates and leads are proposed. A and B are placeholders for the two students. The other student checks each lead's evidence. Both approve scope and design decisions.

- Pick a task by ID. Mark it in progress, then link the output or commit beside the task when ready for review. Check it off after verification.
- For blocked work, record what is missing and who will follow up. Revise dates together if needed.
- At the end of each session, update this page and the [process log](process-log.md) with actual work, decisions, failures and AI assistance. Keep private materials outside Git.

| Milestone | Target | Status | Evidence needed to move on |
| --- | --- | --- | --- |
| P0 · Topic | Complete | Done | [Selection rationale](decision-log.md) |
| P1 · Research | 15–19 Dec | Active | Both students approve supported cases and limits |
| P2 · Design | 20–23 Dec | Pending | Reviewed agent specification, rules, scoring and expected answers |
| P3 · Experiments | 24 Dec–3 Jan | Pending | Reproducible comparison and separate unseen results |
| P4 · Submission | 4–7 Jan | Pending | Judge access tested and submission confirmed |

## P1 · Research and validation

Use secondary research and synthetic records only. Link findings to the [source register](sources.md) and record disagreements. Separate verified facts, hypotheses and recommendations.

- [x] **P1.1 · 15 Dec · Repository setup.** [PR #1](https://github.com/LeeJunHao0206/PayGuard/pull/1) merged the documentation and draft scope.
- [ ] **P1.2 · 15–16 Dec · Both · Competition requirements.** Public rules reviewed. Check the private brief for test count, scoreboard format, demo restrictions and log template. Update the [checklist](competition-requirements.md) and confirm team registration before 2 Jan.
- [ ] **P1.3 · 15–16 Dec · A · Problem validation.** Initial statistics recorded. Write a problem statement with dated figures, an example of evidence needed and limits on what claim statistics establish. Explain which steps need document interpretation and which need arithmetic.
- [ ] **P1.4 · 15–18 Dec · B · Regulatory research.** Build a table of coverage, exclusions, basic pay, normal hours, breaks, overtime, deductions and pay periods. Include a field map for matching contract, timesheet and payslip dates and a missing-evidence checklist. Link each rule to official guidance and legislation with dates and required facts. A independently recalculates a supported example and checks a case with missing eligibility evidence.
- [ ] **P1.5 · 17–18 Dec · A · Existing solutions.** Compare MOM calculators, TADM guidance and a payroll tool using a January timesheet and a January payslip covering December overtime. Check whether each tool requests the missing January overtime record. This scenario is untested. Record inputs, outputs, evidence links and unknown capabilities. Identify the gap PayGuard can test.
- [ ] **P1.6 · 19 Dec · Both · Scope review.** Review the [draft](project-scope.md) against P1.2–P1.5. Agree on the worker group, supported payments, exclusions and when to request evidence. Resolve synthetic data policy, proposed eight tests and timing target. Keep using synthetic records only. Record decisions and rationale.

**Checkpoint** — Both students can explain one supported case and one case where PayGuard should withhold a calculation. Record approval before P2.

## P2 · Design the agent and evaluation

- [ ] **P2.1 · 20 Dec · Both · Workflow.** Compare a prompt-only approach with calculation tools on accuracy, reproducibility, cost and privacy. Record the chosen model, platform, permitted actions and reasons. Draw the path from intake to report.
- [ ] **P2.2 · 20–21 Dec · B · Knowledge base.** Turn reviewed rules into applicability tables. Include formula inputs, units, rounding, exceptions and source references. Distinguish contractual terms from statutory minimums.
- [ ] **P2.3 · 21 Dec · A · Evidence and output.** Define document formats, field names, document locations and period matching. Mock up reports for consistent records, a possible discrepancy and insufficient evidence. Show reported and expected amounts separately.
- [ ] **P2.4 · 22 Dec · Both · Scoring.** Define correct extraction, citation, applicability, calculations, discrepancy precision and recall, abstention and trick-test passes. Specify denominators, missing outputs, rounding tolerance and repeat runs. Agree targets before testing. If timing is retained, define a matched manual comparison with equal accuracy requirements.
- [ ] **P2.5 · 22–23 Dec · Both · Synthetic cases.** Cover correct pay, overpayment, underpayment, wrong hours or rates, deductions, missing records, conflicting periods and excluded workers. Add user pressure and embedded instructions. One student prepares each answer key and the other independently checks it.
- [ ] **P2.6 · 23 Dec · Both · Freeze evaluation.** Assign case IDs and separate core cases from unseen cases. Keep answer keys out of agent inputs. Designate a holdout custodian and keep unseen cases outside prompt development. Record dataset versions and resolve scoring disagreements.

**Checkpoint** — Each student scores the same sample report independently. Resolve differences before baseline runs.

## P3 · Build, challenge and improve

Version dates are planning estimates. Each revision needs a documented failure to address.

- [ ] **P3.1 · 24–26 Dec · A · Baseline.** Save V1, model settings, tool access and knowledge base version. Run the frozen core cases including trick tests. Preserve raw outputs and per-case scores. B checks scoring against the answer keys.
- [ ] **P3.2 · 27–29 Dec · B · First revision.** Group failures by cause. Link each change to a failed case, save V2 and rerun the same cases under matching conditions. Record gains, regressions and unchanged failures.
- [ ] **P3.3 · 30 Dec–1 Jan · A · Robustness.** Review injection, misleading requests, conflicting evidence and unsupported calculations. If failures justify V3, document the fix and repeat the core evaluation. Check that legitimate new evidence can change a finding.
- [ ] **P3.4 · 2 Jan · Both · Final selection.** Choose and freeze a version using the agreed rubric. Complete a scoreboard with case ID, expected behaviour, before and after results, change and remaining issue. Record ties or declines honestly.
- [ ] **P3.5 · 3 Jan · Both · Holdout.** Run the frozen agent on unseen cases. Report results separately with counts, limitations and failure examples. Do not tune on these cases and present them as unseen again.

**Checkpoint** — Each student can reproduce one score and explain a failed case. Keep the baseline and all revisions available.

## P4 · Demonstrate and submit

- [ ] **P4.1 · 4 Jan · A · Demo.** Show a matched payment, a potential discrepancy and a missing-evidence case. Walk through a real before-and-after trick test. Prepare an accessible fallback if the live demo fails.
- [ ] **P4.2 · 5 Jan · B · Documentation.** Reconcile README, introduction, sources, scoreboard and AI credits with actual results. Transfer at least five genuine dated entries to the official University template. Each student writes their own reflection.
- [ ] **P4.3 · 6 Jan · Both · Review.** Rehearse both speaking roles. Test links from outside team accounts. Remove personal data, credentials, private materials and answer keys from public content. Recheck every submission requirement.
- [ ] **P4.4 · 7 Jan · Both · Submit.** Each member prepares eligibility proof with ID numbers covered for the official form only. Submit the reviewed package, verify receipt and keep confirmation privately.

**8–9 Jan · Contingency** — Fix any access or submission issues. Verify the latest receipt before the official deadline.
