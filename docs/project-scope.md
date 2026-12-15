# PayGuard — Project Scope

**Version:** 1.0 (Approved)  
**Date:** 15 December 2026

## Project Objective

Develop an AI-powered salary verification agent that helps workers in Singapore identify potential salary discrepancies through multi-document evidence reconciliation.

## Target Users

Full-time, monthly-rated employees in Singapore who are covered under Part IV of the Employment Act, with an emphasis on workers who regularly perform overtime.

## Core Task

Analyse employment contracts, timesheets and payslips against relevant MOM regulations to identify, calculate and explain potential salary discrepancies.

## MVP Features

- Employment document processing and information extraction.
- Employment eligibility assessment.
- Basic salary and overtime verification.
- Preliminary salary deduction screening.
- Cross-document inconsistency detection.
- Evidence-based discrepancy reporting.
- Missing information and uncertainty handling.
- Responsible AI guardrails and human review.

## Inputs

Employment contracts, timesheets, payslips and necessary supplementary user information.

## Outputs

A structured salary verification report containing verification status, expected and reported salary components, potential discrepancies, calculation breakdowns, supporting evidence, regulatory references, limitations and recommended next steps.

## Scope Limitations

The MVP supports Singapore-based, full-time, monthly-rated employees and ordinary working-day overtime within a single salary period.

It excludes complex shift arrangements, rest-day and public-holiday pay calculations, CPF calculations, industry-specific wage compliance assessments, definitive legal judgements and automatic claim submission.

Development and evaluation will use synthetic or anonymised employment records.

## Proposed Success Criteria

- Overall test pass rate of at least 90%.
- Calculation accuracy of 100% for supported and sufficiently documented cases.
- Discrepancy detection precision and recall of at least 90%.
- Successful handling of all eight predefined trick tests.
- Evidence grounding for all material findings.
- At least 50% reduction in task completion time compared with manual verification.
- Zero unauthorised external actions.

## Responsible AI

PayGuard provides preliminary, evidence-based analysis rather than definitive legal advice. It must communicate uncertainty, protect personal information, refuse inappropriate requests and defer unsupported decisions to human review.

All findings require appropriate human verification before further action.