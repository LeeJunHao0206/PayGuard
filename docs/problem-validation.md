# What can a worker verify from a payslip?

**Task 02.1 · 15 December 2026 · Draft for team review**

**Problem statement.** A worker checking ordinary overtime in Singapore needs to match the hours and pay period on the payslip to the work recorded and the terms agreed, then decide whether a difference needs an explanation.

**Finding.** Official evidence supports investigating this task. It does not establish how many workers miss errors or whether an AI agent improves detection. The strongest case for PayGuard is a specific check a worker can reproduce.

## What the figures show

MOM and TADM report salary claims separately from dismissal claims and other appeals. The figures below use the salary series only. Each annual report links directly to the underlying publication.

| Year and source | Salary claims lodged | Claims per 1,000 employees | Total recovered |
| --- | ---: | ---: | ---: |
| [2023 · §§3, 5, 11](https://www.mom.gov.sg/-/media/mom/documents/press-releases/2024/0802-annex-employment-standards-report-2023.pdf) | 8,125 | 2.19 | S$14 million |
| [2024 · §§3, 5, 15](https://www.mom.gov.sg/-/media/mom/documents/press-releases/2025/0730-annex-employment-standards-report-2024.pdf) | 9,848 | 2.63 | S$19 million |
| [2025 · §§3, 5, 14](https://www.mom.gov.sg/-/media/mom/documents/press-releases/2026/0724-annex-employment-standards-report-2025) | 10,801 | 2.84 | S$22 million |

The rate uses total employment excluding migrant domestic workers. Recovery amounts cover salary claims broadly. They cannot be attributed to overtime errors or treated as savings PayGuard could deliver.

The [2025 report, paragraphs 5–9](https://www.mom.gov.sg/-/media/mom/documents/press-releases/2026/0724-annex-employment-standards-report-2025#page=5) places most claims in the context of employment ending or employers facing financial difficulties. A tool that checks ordinary overtime cannot address many of those causes. The report gives rates of 1.61 per 1,000 local employees and 5.16 per 1,000 foreign employees. Basic salary was a leading claim item for both groups. Overtime was among the three leading items for foreign employees. Those groups do not identify the subset eligible for our MVP.

[On 4 February 2025, MOM](https://www.mom.gov.sg/newsroom/parliament-questions-and-replies/2025/0204-written-answer-to-pq-on-under-reporting-of-overtime-hours-by-employers) reported taking action over the preceding five years against about 40 employers annually for overtime underpayment or non-payment and about 10 annually for inaccurate payslips. These are enforcement counts. The groups may overlap and do not measure all affected workers or deliberate misconduct.

## A documented example

In [TADM’s account of a stall assistant’s claim](https://www.tal.sg/tadm/resources/2024/mediator-goes-the-extra-mile-to-recover-salary-for-employee), a worker lost her job and had difficulty sending supporting documents electronically. A mediator arranged to collect the records, verified the amount due and helped secure payment of salary and overtime. The employer faced financial difficulties.

This case shows why supporting records and human assistance can matter. TADM does not identify every record used or say the worker miscalculated overtime. The case also cautions against assuming that everyone can upload documents easily. It is not a PayGuard test case.

## Which evidence answers which question?

[TADM’s employee filing guidance](https://www.tal.sg/tadm/eservices/employees-file-employment-claim) lists written evidence including employment terms, payment records, CPF statements where available, termination or resignation letters and relevant records such as timesheets. The table gives our interpretation of what each can establish. PayGuard's three core inputs are a narrower set than a complete claim file.

| Question | Evidence | Limit or next check |
| --- | --- | --- |
| What was agreed? | Contract or key employment terms | Check effective dates, amendments, basic salary and ordinary hours. The terms cannot show hours worked. |
| What work was recorded? | Timesheet or attendance log | Check breaks, gaps and conflicting entries. A recorded shift alone cannot settle disputed hours. |
| What did payroll report? | Itemised payslip | Match basic salary, overtime hours, amounts and deductions to their periods. A deduction entry alone cannot establish wrongdoing. |
| What was received? | Payment record, such as a transfer entry | A deposit may cover several components. Ask the worker to verify it privately if receipt is disputed. |
| What changed? | Relevant correspondence or notice | Check dates and context. Refer termination disputes outside the approved scope. |

### Why matching periods comes before arithmetic

[MOM’s payslip guidance, items 9–11](https://www.mom.gov.sg/employment-practices/salary/itemised-payslips) distinguishes the overtime period when it differs from the salary period. [MOM’s hours guidance](https://www.mom.gov.sg/employment-practices/hours-of-work-overtime-and-rest-days) also makes coverage and normal working hours relevant.

**Synthetic illustration, not an experiment.** A January timesheet records six additional hours. The January payslip reports four overtime hours for December. Subtracting four from six compares different periods. The agent should identify both date ranges, request the record covering January overtime and leave the amount unresolved. If matching evidence arrives, reassess coverage, breaks and eligible hours before calculating.

## Why test an agent?

The [approved scope](project-scope.md) focuses on full-time, monthly-rated workers covered by Part IV, ordinary workdays and one salary period. This makes it feasible to check expected answers independently. The research does not establish that this group has the greatest unmet need.

| Proposed responsibility | How to check it |
| --- | --- |
| AI interprets different field labels, links dates to amounts and asks for missing evidence. | Compare extracted facts and document locations with an independently checked answer key. |
| Explicit rules and arithmetic check eligibility and amounts once the inputs are sufficient. | Recompute from cited inputs, showing units and rounding. Withhold a result when applicability is uncertain. |
| A person resolves conflicting records and decides whether to seek help. | Check that reports explain uncertainty and never contact third parties or declare legal liability. |

**Hypothesis for evaluation.** Matching evidence before calculating will reduce false alerts on mismatched periods while retaining detection of genuine shortfalls. Include both a mismatched-period case and a matching-period shortfall in the planned comparison. Measure false positives and missed discrepancies separately.

## Evidence boundaries and review

This secondary review used original MOM and TADM publications, checked on 15 December 2026. The [source register](sources.md) records locators and limits. No interviews, user studies or agent runs were conducted. The data cannot establish individual eligibility, hidden error prevalence, ease of use or the proposed 50% time saving.

For team review, check the annual figures against the cited paragraphs and challenge the suggested response to the January example. [Task 02.2](research/existing-solutions-analysis.md) compares seven workflows. Its January example uses ten and six hours and reaches the same decision when the periods differ. Stage 05 will verify detailed policy rules before operational use.
