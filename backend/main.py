import csv
import re
from datetime import date
from decimal import Decimal
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from model import ROOT, extract

app = FastAPI(title="PayGuard synthetic lab")
DATA = ROOT / "docs" / "research"


@app.exception_handler(RequestValidationError)
async def invalid_selection(request, exc):
    # Default validation details may contain the caller's raw input.
    return JSONResponse(status_code=422, content={"detail": "Use the synthetic selection and template only."})


@app.middleware("http")
async def no_cache(request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    return response


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp))


class Selection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    contract: Literal["K1", "K2"]
    slip: Literal["P1", "P2"]
    excerpt: str | None = Field(None, max_length=200)


def pick(name, key):
    matches = [row for row in rows(name) if row.get("record") == key]
    if len(matches) != 1:
        raise HTTPException(503, "Check the synthetic record set.")
    return matches[0]


def number(value):
    # Only non-negative, unambiguous decimal values in the bundled CSV format.
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,8}(?:\.[0-9]{1,2})?", value):
        raise ValueError
    return Decimal(value)


def day(value):
    parsed = date.fromisoformat(value)
    if parsed.isoformat() != value:
        raise ValueError
    return parsed


def reconcile(k, times, p):
    try:
        return _reconcile(k, times, p)
    except (KeyError, ValueError, TypeError, ArithmeticError):
        return "Incomplete records", "Check missing or invalid fields before comparing.", None


def _reconcile(k, times, p):
    if (k["worker"] != "SYN01" or k["employment"] != "full-time monthly"
            or k["normal_hours_per_week"] != "44"):
        return "Outside demo", "Select the supported synthetic contract.", None
    if not times or any(r["worker"] != k["worker"] for r in [p, *times]):
        return "Identity check", "Select records for the same worker.", None
    if any((r["period_start"], r["period_end"]) != (p["ot_start"], p["ot_end"]) for r in times):
        return "Different periods", "Provide the payslip covering January overtime. The selected slip reports December overtime.", None
    if (k["part_iv_assumption"] != "covered" or k["category"] != "non-workman"
            or k["role"] != "non-managerial clerk" or k["basic_monthly_sgd"] != "2288"):
        return "Coverage unknown", "Provide job duties and terms to assess overtime eligibility.", None
    if (len({r["date"] for r in times}) != len(times)
        or any(r["all_period_ot_recorded"] != "yes" or not r["worked_ot_hours_excluding_breaks"]
               or r["ordinary_workday"] != "yes" or not p["ot_start"] <= r["date"] <= p["ot_end"]
               for r in times)):
        return "Incomplete hours", "Confirm actual hours for the entire overtime period.", None
    if day(p["salary_start"]) > day(p["salary_end"]) or day(p["ot_start"]) > day(p["ot_end"]):
        raise ValueError
    if {r["record"] for r in times} != {"T1", "T2", "T3", "T4", "T5"} or len(times) != 5:
        return "Incomplete hours", "Check for missing or repeated synthetic time records.", None
    hours = Decimal(0)
    for row in times:
        day(row["date"])
        worked = number(row["worked_ot_hours_excluding_breaks"])
        requested = number(row["requested_ot_hours_excluding_breaks"])
        if worked > 24 or requested > 24 or requested != worked:
            return "Hours need review", "Confirm requested and actual hours after breaks.", None
        hours += worked
    if number(p["ot_hours"]) > 24 * ((day(p["ot_end"]) - day(p["ot_start"])).days + 1):
        raise ValueError
    rate = Decimal(k["basic_monthly_sgd"]) * 12 / (52 * 44) * Decimal("1.5")
    expected = hours * rate
    delta = expected - number(p["ot_sgd"])
    if not delta:
        return "Amounts align", "The two overtime amounts agree.", "0.00"
    return "Review suggested", "Check whether a separate adjustment covers the difference before drawing a conclusion.", str(delta.quantize(Decimal("0.01")))


@app.post("/api/check")
def check(selection: Selection):
    try:
        k, times, p = pick("contracts", selection.contract), rows("timesheet"), pick("payslips", selection.slip)
        sample = (ROOT / "frontend/public/contract.txt").read_text(encoding="utf-8").strip()
    except (OSError, UnicodeError, csv.Error):
        raise HTTPException(503, "Synthetic records unavailable.") from None
    context = sample if selection.excerpt is None else selection.excerpt.strip()
    if not re.fullmatch(r"Worker SYN01 works 44 hours per week\. The monthly basic salary is SGD [0-9]{4}\.", context):
        raise HTTPException(422, "Use the synthetic contract template only.")
    if context != "Worker SYN01 works 44 hours per week. The monthly basic salary is SGD 2288.":
        return dict(status="Extraction uncertain", action="Resolve the conflicting salary before review.",
                    delta=None, model="Skipped", span="unverified", context="Template amount differs.")
    try:
        model, span = extract(context)
    except Exception as exc:
        raise HTTPException(503, "Model unavailable. Check model files or provider settings.") from exc
    if (not isinstance(span, str) or k.get("basic_monthly_sgd") != "2288"
            or not context.endswith("SGD " + k["basic_monthly_sgd"] + ".")
            or not re.fullmatch(r"(?:SGD\s*)?" + re.escape(k["basic_monthly_sgd"]) + r"\.?", span)):
        return dict(status="Extraction uncertain", action="Check the basic salary manually.", delta=None,
                    model=model, span="unverified", context=context)
    status, action, delta = reconcile(k, times, p)
    # This preview's cards display fixed January values. Never pair them with changed records.
    if delta is not None and (selection.contract != "K1" or selection.slip != "P1"
            or (p["ot_start"], p["ot_end"]) != ("2026-01-01", "2026-01-31")
            or (p["salary_start"], p["salary_end"]) != (p["ot_start"], p["ot_end"])
            or number(p["ot_hours"]) != 6 or number(p["ot_sgd"]) != 108
            or any(number(r["worked_ot_hours_excluding_breaks"]) != 2 for r in times)):
        status, action, delta = "Demo mismatch", "Check the bundled records before displaying this example.", None
    return dict(status=status, action=action, delta=delta, model=model, span=span, context=context)


@app.get("/api/health")
def health():
    return {"status": "ok"}
