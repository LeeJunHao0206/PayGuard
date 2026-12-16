# PayGuard local prototype · 04.1

Use only the bundled synthetic records. Python 3.12, Node.js 22 LTS and npm are recommended. Run from the project root in PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe backend/model.py
.\.venv\Scripts\python.exe -m pytest -q backend
.\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --host 127.0.0.1 --port 8041
```

Open a second terminal at the project root.

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Visit http://127.0.0.1:3041 and press **Check overtime** in each scenario. Stop both terminals with Ctrl+C. First setup downloads dependencies and the [quantised DistilBERT model](https://huggingface.co/Xenova/distilbert-base-cased-distilled-squad). The loader checks SHA-256 hashes. Local inference needs no key. Leave PAYGUARD_PROVIDER unset. The optional Gemini adapter is untested and would send the synthetic text to a third party.

| Case | Expected observation |
| --- | --- |
| A | 10 hours compared with 6 paid. Possible S$72 difference, subject to review. |
| B | December overtime on a January slip. Request the matching period and withhold a difference. |
| C | Eligibility unknown. Ask for job duties and terms before calculating. |

The model extracts one salary span from the strict SYN01 text template. Try **Template** and **Load .txt** with a copy containing 1976 instead of 2288 to exercise the conflict check. Python checks the span against the research records and performs the arithmetic. The screen describes fixed examples. Arbitrary contracts, PDFs, real personal information and public hosting are outside this prototype. These checks do not count toward the formal baseline, V1 or V2 evaluation.

## Optional cloud trial

Review [eligibility and data restrictions](decision-log.md#platform-selection) first. Only in a private, eligible free-tier environment, supply GEMINI_API_KEY through a local secret manager and set PAYGUARD_PROVIDER to gemini in the backend process. Restart FastAPI and run case A. Verify the returned model is gemini-3.1-flash-lite and the span is 2288. Stop on quota or configuration errors. Remove both variables and restart to return to local inference. Never put a key in Git, browser code or screenshots. Tests force local inference or stubbed responses.
