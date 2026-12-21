# PayGuard

Workers in Singapore may struggle to identify salary discrepancies because relevant information is spread across employment contracts, timesheets, payslips, and employment regulations. Although existing tools provide salary calculations and employment dispute assistance, workers may still need to manually reconcile multiple documents and establish supporting evidence.

PayGuard aims to simplify this process through an AI-powered agent that cross-references employment records against relevant MOM guidelines, identifies potential discrepancies, explains its findings with supporting evidence, and recommends appropriate next steps for human review.

## Stage 05 · Employee pay knowledge base

Read [05.1 employment rules](docs/knowledge/employee-rules.md) and [05.2 evidence and calculations](docs/knowledge/evidence-and-calculations.md). Run `python -m pytest -q backend/test_pay_reference.py` for the standalone reference checks. The live demo still covers the bundled monthly OT examples.

The team reviewed [problem validation](docs/problem-validation.md) and the [solution comparison](docs/research/existing-solutions-analysis.md).

[Run the local prototype](docs/platform-poc.md) to check three synthetic overtime cases with Next.js, FastAPI and local DistilBERT.

[Registration and access](docs/competition-requirements.md) were confirmed by the team. Confirm three [external testers](docs/external-testing-plan.md) privately before 22 December.

Two-student University entry for YAI Singapore Season 26/27, Quest 4. See the [04.1 platform decision](docs/decision-log.md#platform-selection). Both students approved the employee-only v1.1 scope, specification and guardrails. Formal evaluation is pending.

Start with the [roadmap](docs/project-roadmap.md). Review the [source register](docs/sources.md), [decisions](docs/decision-log.md), [submission checklist](docs/competition-requirements.md) and [process log guide](docs/process-log.md).

See the [approved scope v1.1](docs/project-scope.md) and [open decisions](docs/decision-log.md#open-for-team-review). The evaluation targets are team goals. Results will come from a shared 20-case comparison of the plain model, V1 and V2, plus a separate external challenge exercise.

Use synthetic records only. Read [development instructions](AGENTS.md) before contributing.
