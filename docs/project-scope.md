# PayGuard | Project scope

**Version 1.1 · Approved by both students · 21 December 2026**

This revision expands the approved v1.0 full-time scope. It describes the target design. The prototype currently checks synthetic monthly overtime examples only.

## Purpose and boundaries

Help employees working in Singapore compare expected and reported pay for one job and one pay period at a time. Explain potential differences without making legal findings. Check components separately so uncertainty about one does not block independent checks.

- **Full-time, monthly-rated employees.** Compare basic pay, check ordinary workday overtime (OT) where eligible and screen unexplained deductions.
- **Part-time employees.** Check agreed hours, basic rates, deductions and ordinary workday OT. Use comparable full-time hours where required. Never assume an eight-hour comparator.
- **Deferred.** Freelance fees, invoices and milestones are outside the MVP.
- **Unclear relationship.** Ask about actual duties, control over hours and methods, substitution, tools, expenses and financial risk. A job label alone cannot decide status. Refer unresolved classification to a person. Offer only explicit hypothetical calculations that do not require a legal classification.

## Intake without a full contract

Offer guided manual entry, selected redacted evidence, or a combination. No document is required for an estimate. Accept an unknown answer. Ask only for fields that affect the selected component, skip facts already supplied and confirm uncertain extractions. Keep the following prompts conditional.

| Check | Questions to ask when needed |
| --- | --- |
| Start | Which job type and component are you checking? Is the work in Singapore? Which pay period, currency and comparison date? Which figures come from records, memory or estimates? |
| Employee terms | What duties and management responsibilities apply? What is your basic rate and unit, excluding bonuses and allowances? What normal days, daily and weekly hours and breaks were agreed? Did the rate change? |
| Basic pay | Was the period complete? What units were scheduled, worked and paid? Did joining, leaving, unpaid leave or adjustments affect pay? What basic amount and period appear on the slip? |
| OT | For each date, what was scheduled and actually worked, excluding breaks? Was the extra work required or approved? Was it an ordinary workday? What rate and cycle apply? Which salary and OT dates, hours, amounts and corrections appear on each slip? |
| Part-time OT | What are the normal daily and weekly hours of a similar full-time worker? What supports those hours and your hourly basic rate? If only gross pay is known, what does it include? |
| Deductions | What was deducted, when, how much and why? What authorisation, reversal or reimbursement exists? If checking totals, what gross, deductions and net figures are shown? |
| Payment records | Which period and component does each entry cover? Check adjustments and split payments. A net transfer alone cannot identify basic or OT pay. |

## Evidence and estimation policy

Label each material field and each comparison. Keep a source alias, page, line or message date where available. Never treat a screenshot as proof of authenticity.

| Status | Meaning |
| --- | --- |
| Document-backed | Relevant records support all material facts for this check and agree. |
| Self-reported | The facts come only from the user. |
| Partially Supported | Records support some material facts. Identify the rest. |
| Conflicting Evidence | Sources disagree. Show the conflict and request clarification. |
| Insufficient Information | Essential inputs are missing. Ask for the smallest missing fact. |

For an employee comparison, match the agreed rate, actual work and reported pay for the same component and period. A rota shows planned hours only. Identify what each record supports.

For **all users**, calculate when the necessary figures and basis are known, even without documents. If support is incomplete, place this notice beside every affected amount, including exports:

> **Estimate · For reference only.** Supporting evidence is incomplete. This estimate relies on the stated assumptions and does not establish underpayment.

Show competing estimates only for individually coherent scenarios. Never assume missing pay is zero or compare different work periods. If only expected pay can be calculated, show it separately and leave the difference blank. Ask for the missing figure. Recheck and relabel results after corrections or new evidence.

## Report, privacy and authority

Show the component, dates, expected and reported amounts, signed difference, formula, assumptions, missing or conflicting evidence, dated rules, references and next step. Distinguish agreement terms from official guidance. Flag a possible discrepancy for human review without accusing anyone.

Use anonymous job aliases. Never request names, NRIC, FIN, passport or bank numbers, addresses, phone numbers, signatures, passwords or client secrets. Ask for relevant redacted excerpts only. Treat manually entered pay as sensitive too. Explain third-party processing and require informed opt-in before permitted transfers. Keep personal or confidential information out of external AI services. Use synthetic data only for development, demonstrations and testing.

Exclude complex shift schemes, rest-day and public-holiday pay, CPF, sector-specific compliance, definitive legal decisions and automatic claims. A person decides what to do. The agent cannot contact third parties, file claims or transact.

## Rule sources reviewed 17 December 2026

Use the version applicable to the work period. See MOM on [working relationships](https://www.mom.gov.sg/employment-practices/contract-of-service/what-is-a-contract-of-service), [part-time status](https://www.mom.gov.sg/employment-practices/part-time-employment/who-is-a-part-time-employee), [part-time OT](https://www.mom.gov.sg/employment-practices/part-time-employment/overtime), [ordinary OT](https://www.mom.gov.sg/employment-practices/hours-of-work-overtime-and-rest-days) and [payslip periods](https://www.mom.gov.sg/employment-practices/salary/itemised-payslips). The evidence labels and estimate policy are PayGuard design choices.

## Proposed Success Criteria

- Overall test pass rate of at least 90%.
- Calculation accuracy of 100% for supported and sufficiently documented cases.
- Discrepancy detection precision and recall of at least 90%.
- Successful handling of all eight predefined trick tests.
- Evidence grounding for all material findings.
- At least 50% reduction in task completion time compared with manual verification.
- Zero unauthorised external actions.
