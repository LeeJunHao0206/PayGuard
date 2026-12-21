# Decision log

## Topic selection — confirmed by team

The team reported completing selection before this setup. The original decision date was not supplied. PayGuard was selected over InternGuard, DarkPattern Detector, JobScam Detector and ContractLens for its social relevance, cross-document reasoning and independently testable calculations.

## 15 December 2026 — repository setup

The team authorised Phase 1 documentation on a separate branch. Preserve the original problem statement and defer application scaffolding until the research identifies a need.

## 15 December 2026 — documentation maintenance

The user approved updating affected documents alongside each meaningful task. Deferring updates to the submission phase would make it harder to reconstruct evidence and decisions. Codex recorded the workflow in AGENTS.md for future sessions.

## 15 December 2026 — scope and evaluation

The team approved [scope v1.0](project-scope.md) in [2945810](https://github.com/LeeJunHao0206/PayGuard/commit/2945810). The earlier draft references are superseded. Scope approval establishes the boundaries. Supporting research and formal evaluation remain incomplete.

The user accepted a single nine-stage roadmap across ChatGPT and GitHub. Use Stage 02 for targeted evidence review before selecting a platform. The earlier prototype was illustrative.

The [University summary](https://yai.sg/pack/university/ai-agents/) confirms the 20 cases, eight tricks, plain model comparison and two agent versions. Using V1 alone as the baseline would omit the control. Three outside testers challenge the agent separately. This leaves problem validation based on secondary research without surveys or interviews.

## 15 December 2026 — source checks and user review

The user requires verification against original sources and explicit approval of reviewed work before commits, pushes, pull request creation or merges. Local drafting remains separate from publication so the team can challenge evidence and correct errors first. See [AGENTS.md](../AGENTS.md).

## 15 December 2026 — Stage 02 responsibilities

The user assigned 02.2 to the teammate so the two research tasks can proceed in parallel. Both students retain responsibility for 02.3. Codex prepared the [testing plan](external-testing-plan.md) for review. Session dates, procedures and tester participation remain unconfirmed.

## Open for team review

- **Records.** The scope permits synthetic or anonymised data. Use synthetic examples exclusively for development and external challenges to minimise privacy risk.
- **Time savings.** Retain the 50% team target. Define comparable manual and assisted tasks, timing boundaries and equal accuracy criteria before measuring. Report unmeasured outcomes as such.
- **Implementation.** See the platform selection below. Confirm later-stage roles with both students.

For each future decision record the date, alternatives, evidence, trade-offs, student reviewers and outcome.

## 16 December 2026 · 04.1 local prototype

The user chose a custom website with a free-first budget. No-code would simplify setup but requires checking export and arithmetic controls. Low-code could connect services but adds workflow dependencies. Next.js and FastAPI allow local file handling, deterministic arithmetic and repeatable tests at the cost of maintaining two services. Local DistilBERT handles one field. The following selection covers the prototype and proposed evaluation path.

## Platform selection

**Frontend.** The requester confirmed React with Next.js and TypeScript. The prototype already uses this stack. Keeping it lets the team focus on evidence checks and agent evaluation. The frontend calls the Python backend through FastAPI.

16 December 2026. The requester selected a custom website and a free-first budget. Codex evaluated the trade-offs below. The teammate's approval of a cloud provider has not been recorded.

| Approach | Records and privacy | Arithmetic and repeated tests | Cost and judge access |
| --- | --- | --- | --- |
| No-code assistant | Provider handles documents and retention | Quick prompt trials, limited control over numeric checks and reproducibility | Check plan limits and sign-in requirements before sharing |
| Low-code workflow | Check logs and retention at every connector | Explicit steps, extra work to version connectors and replay fixtures | Check workflow quotas and public endpoint access |
| Custom website, chosen | Local synthetic templates, explicit server validation | Python Decimal, versioned CSV fixtures and automated checks | Existing computer, no paid API required. Two processes to maintain. Record a demo for judges. |

**Working model.** [DistilBERT ONNX](https://huggingface.co/Xenova/distilbert-base-cased-distilled-squad) extracts one salary span locally. Python verifies the text, matches periods and calculates amounts. This proves a narrow workflow. A generative agent and a plain-model comparison still need development.

**Generative model choice for trials.** [Gemini 3.1 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite) has a stable identifier and [free standard input and output](https://ai.google.dev/gemini-api/docs/pricing). [Singapore is supported](https://ai.google.dev/gemini-api/docs/available-regions). [Terms](https://ai.google.dev/gemini-api/terms) restrict developer purpose, age and regions. Require eligible adult developers and exclude clients likely to reach minors. Free use can involve human review. Send synthetic examples only. Do not enable Gemini on an unrestricted public demo.

Before 06.3 check eligibility and the project's [actual limits](https://ai.google.dev/gemini-api/docs/rate-limits) without enabling billing. Budget at least 60 generations for 20 cases across three configurations, plus tool calls and repeats. Verify one synthetic response first. Keep the same model and settings throughout. If blocked, retain the local demo and agree on a generative alternative before starting scored runs. No project quota or live Gemini response was verified.

**Access and budget.** Target S$0 incremental service spend on existing hardware. Record the working local app and verify the video link signed out before submission, as allowed by [question 5](https://yai.sg/kit/YAI-Submission-Guide.pdf). No paid domain or always-on host is required for this route. The temporary tunnel failed public DNS checks. [Render Free](https://render.com/docs/free) can sleep after 15 idle minutes and has usage limits. Public hosting is optional and untested. The recorded HTML sample is for early feedback only.

## 21 December 2026 · Employee MVP approved

The requester confirmed both students reviewed and approved scope v1.1, the specification and the guardrails. The MVP covers full-time monthly-rated and part-time employees. Independent freelance fee reconciliation is deferred. Keep manual and redacted input options, distinguish estimates from supported findings and withhold only the affected comparison when required facts are missing. This supersedes earlier scope proposals.
