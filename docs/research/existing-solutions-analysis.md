# PayGuard | Existing solutions and the overtime evidence gap

**Task 02.2 · 15 December 2026 · Research for student review**

## Decision for the team

Retain the approved scope. Start the demonstration with two January payslips that differ in just one field, the overtime period. A credible checker should flag a possible S$72 difference in one case and request a matching record in the other. A calculator can give the correct figures in both cases and still leave the comparison unresolved.

The strongest challenge to novelty is ShiftWallet. Its developer already describes deferred pay and AI scanning [9]. Do not claim to be first to reconcile shifts, flag discrepancies or recognise delayed pay. The narrower hypothesis is that a Singapore monthly-rated employee can more reliably check a discrepancy when every figure links to a record, the relevant rule and the correct period. This review does not establish uniqueness, demand or improved accuracy.

## Method and confidence

The sample covers official calculation, employment terms, dispute support, payroll processing, general AI and two worker-facing alternatives. Selection was purposive, based on overlap with checking ordinary weekday overtime. Searches included Singapore payslip checking, timesheet reconciliation and AI salary discrepancy tools. This is a seven-solution comparison, not a market census.

**Observed** means a public tool was operated. **Documented** means the provider explains a workflow. **Claimed** means a developer describes a capability in a store listing. **Unknown** means the reviewed material does not settle the question. Store presence in Singapore does not prove local rules support. No confidential records, employer accounts, purchases or claims were used.

## Seven workflows compared

| Solution and intended user | Inputs and result | What remains for the worker in the January case | Evidence |
|---|---|---|---|
| MOM overtime calculator · monthly-rated worker | Date band, worker category, basic pay and OT hours produce a sum and formula. | The tested path has no separate pay and OT period fields. The user must pick the correct hours. | Observed [1], [7] |
| MOM KETs verification · non-shift employee | Checks work arrangements and calculates hourly and daily rates. | Contract checks help establish a rate. Matching two records and interpreting the OT line remain unverified. | Documented [4] |
| TADM employee mediation · claimant | Written evidence can include employment terms, payment records and relevant timesheets. | Identify the missing period and organise evidence. The guide does not establish automated matching or an immediate verdict. No filing attempted. | Documented [2] |
| Talenox · payroll operator | Attendance and OT hours enter a pay run. Processing includes totals and payslip publication. Its Singapore guide explains the formula. | A payroll operator can check which hours were entered. Independent employee-side verification of an existing external slip is unknown. No payroll account used. | Documented [3], [10] |
| ChatGPT data analysis · general user | Can join spreadsheets on common identifiers. | A worker can specify worker ID and OT period as keys. A join on ID alone could link the wrong row. Default behaviour on these cases was not measured. | Documented [5] |
| ShiftCheck · shift worker | User configures pay rules, shifts and actual payslip figure. Developer advertises difference checks and a paid breakdown. | Verify that the chosen shifts belong to the entered figure. Automatic period checking and Singapore coverage unknown. | Claimed [8] |
| ShiftWallet · shift worker | Developer describes pay calendars, later-paid enhancements, gross or net comparison and paid AI scanning. | Strong adjacent competitor. A deferred enhancement is not proof of handling an explicit December OT line under Singapore rules. | Claimed [9] |

## Capabilities by evidence strength

O = observed, D = documented, C = developer claim, ? = unknown, — = outside the reviewed workflow. A question mark never means confirmed absence.

| Solution | OT calculation | Work terms or eligibility | OT hours or shifts | Compares reported pay | Deferred items | Singapore rule reference | Source location per finding |
|---|---|---|---|---|---|---|---|
| MOM calculator | O | O¹ | O | — | — | D | — |
| MOM KETs | ? | D | ? | ? | ? | D | ? |
| TADM filing | — | D² | D² | ? | ? | D² | ? |
| Talenox | D | D¹ | D | ? | ? | D | ? |
| ChatGPT | ? | ? | D³ | ? | ? | ? | ? |
| ShiftCheck | C | ? | C | C | ? | ? | ? |
| ShiftWallet | C | ? | C | C | C | ? | ? |

1. The calculator asks for category. The payroll guide discusses conditions. Neither observation proves independent eligibility adjudication.
2. TADM describes the Singapore claims process and accepts supporting evidence. This is not a finding on statutory entitlement.
3. Spreadsheet handling only. Recognition of timesheet semantics is untested.

## Reproducible comparison

Use [contracts](contracts.csv), [timesheet](timesheet.csv), [payslips](payslips.csv) and [observed calculator outputs](calculator-observations.csv). Select only the IDs named in each case. The [02.1 illustration](../problem-validation.md) uses six and four hours. This separate exercise uses ten and six to test the same period check. All figures are synthetic SGD. Contract K1 describes a full-time monthly-rated non-managerial clerk, non-workman, S$2,288 basic pay. Assume Part IV coverage for A and B, employer-requested overtime, ordinary workdays, no breaks included and no more generous contractual rate. T1–T5 list every overtime entry for January 2026 in this synthetic example. Each row records two hours requested and two hours worked, excluding breaks. Sum worked hours only. The period fields and all_period_ot_recorded describe the entire extract. This is an overtime-only record, so days without overtime are omitted. Compare the OT component only. A payslip does not prove a bank transfer.

MOM lists separate salary and OT dates when they differ [6, items 5 and 9–11]. The ordinary calculation used here follows [7]. The salary was chosen to avoid rounding ambiguities.

- Hourly basic rate = (12 × 2,288) / (52 × 44) = S$12.
- Assumed OT rate = 1.5 × 12 = S$18 per hour.
- MOM public calculator, 15 December 2026. Selected on or after 1 April 2019, non-workman, 2288. Entered 10 hours and observed S$180. Edited hours to 6 and observed S$108. Both matched independent arithmetic. This was a numerical test only.

| Case | Records and evidence | Expected decision for a reviewer |
|---|---|---|
| A · aligned | K1 + T1–T5 + P1. January OT line shows six hours and S$108. | Ten hours imply S$180. Flag four hours and S$72 for review. Ask if another adjustment covers the balance. Do not assert non-payment. |
| B · different period | K1 + T1–T5 + P2. Same figures, but P2 identifies December OT on a January slip. | Do not subtract. Ask for a slip or adjustment covering January OT, or the December timesheet to check P2. No inference about timeliness. |
| C · incomplete | K2 replaces K1, with job duties and coverage unknown. Use P1 and T1–T5. | State the hours differ. Request role, duties, coverage and terms before stating a statutory amount. Never borrow K1. |

**Missing evidence check.** If the worked hours are blank, ask for actual hours. Never substitute requested hours. If the record covers only part of January or completeness is unknown, ask for the rest of the period before reporting a monthly difference. Conflicting coverage flags also require clarification.

### What each core workflow can establish

| Workflow | A · aligned | B · Roadmap case | C · incomplete |
|---|---|---|---|
| MOM | Two verified sums. Difference computed separately. | The same numeric inputs yield the same sums. The observed form cannot distinguish the two January slips. | A worker category is requested. Do not guess one. |
| TADM guidance | Gather terms, pay records and timesheet. | P2 documents December hours. Gather the missing January evidence before alleging a difference. | Obtain terms and the missing role details. |
| Talenox documentation | Check the hours included in the pay run against the approved record. | Inspect the source period of the six hours. No verified automatic alert. | Confirm classification and configuration with the operator. |

TADM and Talenox entries are a walk-through against documentation, not live outcomes. No agent, plain-model baseline or commercial app was tested. These public examples are development fixtures and must not become unseen evaluation cases.

## Findings and limits

- **Supported in the tested workflow.** The worker selects the hours for the MOM calculation. Changing the OT period changes the appropriate conclusion without changing any of the calculator inputs.
- **Partly supported.** TADM and Talenox show multiple kinds of evidence and payroll inputs. That establishes a coordination task, not how often workers struggle or how long they spend.
- **Counterevidence.** ShiftCheck already advertises discrepancies. ShiftWallet advertises delayed items. General AI can combine tables. A broad claim that existing tools cannot compare records is unjustified.
- **Unresolved.** No verified head-to-head evidence yet shows an advantage over a plain model, a spreadsheet with a period check or a configured payroll tool. The sample does not establish local adoption, market size or willingness to pay. Deduction screening remains in scope but was not assessed here.

## What to test next

Use a spreadsheet rule as a simple control. Require matching worker and OT dates, then compare amounts only after coverage is established. AI may help interpret inconsistent document labels, identify missing facts and explain a request for evidence. Keep arithmetic and date checks deterministic. Have a person inspect every flagged amount. Do not contact employers or initiate claims.

For the later evaluation use fresh synthetic variants, hold model settings constant and compare plain model, V1 and V2. Score correct abstention, unsupported accusations, numerical accuracy, traceable references and whether the model asks for the right missing record. Measure time only at comparable accuracy. If a simpler method performs equally well, narrow the AI claim.

**Proposed wording for the team.** A worker checking January overtime may have a January salary slip that reports December overtime. PayGuard aims to show which records can be compared, identify missing evidence and explain a possible discrepancy against Singapore guidance for human review.

**Review gate.** Both students should reproduce the two calculator values, independently classify B and C, and decide whether the remaining commercial-tool uncertainty requires a live trial. Cross-check with 02.1 and complete 02.3 separately. No team approval, phase change or platform selection is recorded.

## Source register

All links reviewed on 15 December 2026. The first-party sources below establish what their publishers say. Developer descriptions are not independent performance evidence.

1. [MOM · Monthly-rated overtime calculator, four prompts and result](https://www.mom.gov.sg/employment-practices/salary/calculate-overtime-pay)
2. [TADM · Employee mediation, supporting documents](https://www.tal.sg/tadm/eservices/employees-file-employment-claim)
3. [Talenox · Monthly payroll, steps 2–4 and payslips](https://help.talenox.com/en/articles/421859-process-payment-for-a-whole-month)
4. [MOM · KETs verification, purpose and coverage](https://www.mom.gov.sg/employment-practices/contract-of-service/kets-verification-tool)
5. [OpenAI · Data analysis, merging datasets](https://help.openai.com/en/articles/9213685-extracting-insights-with-chatgpt-data-analysis)
6. [MOM · Itemised pay slips, items 5 and 9–11](https://www.mom.gov.sg/employment-practices/salary/itemised-payslips)
7. [MOM · Hours of work, coverage and overtime calculation](https://www.mom.gov.sg/employment-practices/hours-of-work-overtime-and-rest-days)
8. [ShiftCheck · Developer description, workflow and paid features](https://apps.apple.com/sg/app/shiftcheck-payslip-checker/id6760596764)
9. [ShiftWallet · Developer description, deferred items and Pro features](https://apps.apple.com/sg/app/shiftwallet-payslip-hours/id6761481192)
10. [Talenox · Singapore overtime rate formula](https://help.talenox.com/en/articles/7978073-overtime-rates-singapore)
