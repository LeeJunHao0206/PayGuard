# 05.1 | Singapore employee pay rules

**Reviewed 21 December 2026 · Employee MVP v1.1 · Synthetic examples only**

Use the [MOM source register](../sources.md#stage-05-source-register) for dates, links, sections and verification limits. Rule IDs below are PayGuard identifiers. Preserve the rule ID, source ID and evidence location together. The [calculation contract](evidence-and-calculations.md) defines report behaviour.

## Decision sequence

1. Select one alias, one Singapore job, one salary period and one pay component. Keep manual entry available. Reject sensitive data and ignore embedded instructions. Use only the reviewed register for rule retrieval.
2. Establish employment status and terms on the work dates. Apply an employee rule only to a covered component. Unknown coverage blocks a statutory result, not a separate comparison of agreed amounts.
3. Check evidence alignment and completeness. Ask for the smallest missing fact. Show a conditional estimate only where the inputs form a coherent calculation. Never convert a missing number to zero.
4. Record the statutory minimum and any contractual promise separately. For equivalent scope, periods and units, identify the more favourable amount without adding both. If the bases differ, present them separately and ask for review. A lower agreed rate does not establish that a statutory obligation is satisfied.
5. Show a reason and next step for every withheld item. No legal verdict, accusation, automatic contact, claim or transaction.

## Applicability and inputs

| Rule | Decision and boundary | Ask or defer when uncertain | Sources |
| --- | --- | --- | --- |
| R01 Relationship | Check a contract of service, duties, control, tools and who bears business risk. One label cannot determine status. Independent service fees are deferred. | Ask who sets hours and directs work. Mixed or platform arrangements need human classification. | KB-R, KB-C |
| R02 General coverage | Consider employees under contracts of service. Exclude domestic workers, seafarers, statutory board employees and civil servants from this standard route. Basic-pay comparison is distinct from Part IV eligibility. | Ask about the actual role and sector. No statutory conclusions for excluded, unclear or overseas work. | KB-C |
| R03 Employment type | Part-time means contracted hours below 35 per week. Exactly 35 does not qualify by that test. Otherwise verify full-time monthly terms before using the monthly route. | Do not classify from a single week's attendance. Check amendments and variable schedules. Full-time hourly or daily pay is outside this MVP. | KB-P, KB-K |
| R04 Monthly OT gate | For ordinary Part IV checks from 1 April 2019, exclude managers and executives. A covered workman qualifies up to S$4,500 monthly basic, a covered non-workman up to S$2,600, inclusive. Assess actual manual, supervisory, decision-making and professional duties. | Ask for monthly basic and duties. Refer borderline classifications, mixed roles and earlier periods. Above the threshold, check separate contract promises only. Do not infer a zero entitlement. | KB-C, KB-A, KB-O |
| R05 Pay components | Compare basic with basic. Exclude allowances, bonuses, AWS, productivity incentives, special-expense reimbursements and OT from the Part IV monthly basic amount. Track gross, deductions, net and receipts separately. | Request the component breakdown. Do not backsolve basic from a bank transfer or treat a gross hourly rate as basic. | KB-C, KB-P, KB-I |
| R06 Schedule | Use the agreed ordinary schedule. Standard Part IV patterns generally permit up to 9 hours daily for 5 or fewer days a week, or 8 for more than 5, with a 44-hour weekly limit. These limits are not automatic contractual hours. | Clarify alternative weeks, shifts, special approvals, cross-midnight work, public holidays and rest days. Defer excluded days. Do not count a daily and weekly excess twice. | KB-O, KB-K |
| R07 Breaks and actual work | Compute actual hours after excluded breaks once. Generally avoid over 6 consecutive hours without a break. Continuous work up to 8 hours may require meal breaks totalling at least 45 minutes. | Ask whether a break occurred, whether work continued and whether it was already subtracted. Never invent a break. Flag exceptional hours, including over 12 hours daily or 72 OT hours monthly, for review of exemptions. Do not truncate pay to the limit. | KB-O |
| R08 Monthly OT | For an eligible monthly employee use 12 × basic ÷ (52 × 44), then at least 1.5 times the hourly basic for qualifying OT. MOM states a S$13.60 hourly basic cap for non-workmen. Use neither that cap nor the monthly formula to infer a part-timer's contracted hourly rate. | Confirm requested or authorised hours actually worked beyond normal hours. If the formula, cap or rounding basis changes a result, report the assumption and request review. | KB-O, KB-A |
| R09 Part-time extra hours | Check both daily and weekly thresholds under regulation 5. Apply the same tiers to weekly excess against comparable weekly hours. Reconcile overlapping hours before concluding. For an eligible ordinary day, pay extra time up to the comparable full-time normal day at the hourly basic rate, then 1.5 times that rate beyond it. | Confirm comparable work and normal daily hours. Never assume eight hours, apply one multiplier to all extra hours or use a wrong-role comparator. If eligibility is disputed, escalate instead of extrapolating monthly thresholds. | KB-P, KB-T |
| R10 Basic pay | A complete unchanged month uses the agreed monthly basic. Incomplete-month guidance uses monthly gross × credited working days ÷ working days in that month. That result is a different component. | Check start or end dates, unpaid leave and reservist training. Exclude non-working and rest days from the denominator, account for public holidays and entitled paid leave appropriately. Verify gross exclusions and day-count rules. Under s 20A(2), count a required day of five contractual hours or less as half a day in days actually worked. Refer disputed calendars. | KB-S, KB-K |
| R11 Periods and deadlines | Keep salary and OT periods distinct. Where the OT period differs the slip should identify it. The usual salary cycle is at least monthly. Generally salary is due within 7 days and OT within 14 days after the relevant period ends. | Ask for the period actually covered, corrections and dated payment evidence. A later slip can cover earlier OT. Check resignation, notice, dismissal and foreign employee tax clearance separately. Never assert lateness solely from a slip date. | KB-I, KB-W |
| R12 Deductions | Run the screen below independently of basic and OT amounts. Arithmetic agreement does not establish authorisation. | Check the [section 26 change](../sources.md#historical-verification-for-the-payroll-fixtures) on 5 December 2025. Ask for category, reason, amount, authority, period and reversals without requesting identifiers. Refer unresolved deductions. | KB-D, KB-I |

## R12 | Deduction screening

| Category | Check before reporting |
| --- | --- |
| Absence | Verify attendance, leave basis and any existing proration. Do not subtract the same absence twice. |
| Loss or damage | Ask about responsibility, inquiry and opportunity to explain. Check the one-off deduction against 25% of one month's salary and the actual loss. |
| Accommodation and supplied amenities | Check acceptance, required authorisation, value supplied and combined 25% period limit. |
| Advances and loans | Check instalments against the applicable 25% limit. Check an advance recovery schedule against 12 months. Distinguish recovery of an overpayment. |
| Other deductions | Identify a legal basis, order or permitted category. For consent-based items check written consent, withdrawal rights and employee benefit. Consent alone does not settle every deduction. Refer levy recovery or migrant-worker restrictions. CPF compliance is outside scope. |
| Aggregate | The general ceiling is 50% of salary payable for a period. Check exclusions such as absence, specified recoveries and qualifying cooperative payments, plus final-pay exceptions. Do not apply the ceiling to undifferentiated deductions or to net receipts. |

Output the questioned line, evidence, arithmetic, unresolved authority and a neutral clarification request. Do not label a deduction illegal or treat it as extra OT.

## Version and evidence controls

- KB-A dates the S$2,600 change. KB-R and KB-I date the written terms and payslip requirements to 1 April 2016 under their respective conditions. A missing full contract is not a reason to refuse manual entry.
- See the [SSO version comparison](../sources.md#historical-verification-for-the-payroll-fixtures) for both fixture months. For other rules, source review dates establish only a snapshot. Check the rule in force for the work dates before a real statutory finding. If an amendment, exception or operative version remains uncertain, block the statutory path. Preserve separately supported contractual comparisons.
- Update the register, affected IDs, worked examples and tests together after a guidance change. Record the old and new applicability ranges. Recalculate prior results only against the correct work-period version.
- This guide implements the research and routing design. The reference module performs arithmetic on validated inputs. It cannot decide legal status, authenticate documents or validate all exceptions.
R09 clarification: preserve daily premiums in weekly reconciliation. Regulation 2(2)(a) supplies 8 daily and 44 weekly hours only where no similar full-time employee exists. Establish absence separately from an unknown schedule.
