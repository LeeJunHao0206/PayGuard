import csv
import re
from decimal import Decimal
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from model import ROOT, extract

app = FastAPI(title="PayGuard synthetic lab")
DATA = ROOT / "docs" / "research"


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp))


class Selection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    contract: Literal["K1", "K2"]
    slip: Literal["P1", "P2"]
    excerpt: str | None = Field(None, max_length=200)


def pick(name, key):
    return next(r for r in rows(name) if r["record"] == key)


def reconcile(k, times, p):
    if not times or any(r["worker"] != k["worker"] for r in [p, *times]):
        return "Identity check", "Select records for the same worker.", None
    if any((r["period_start"], r["period_end"]) != (p["ot_start"], p["ot_end"]) for r in times):
        return "Different periods", "Provide the payslip covering January overtime. The selected slip reports December overtime.", None
    if k["part_iv_assumption"] != "covered" or k["category"] == "unknown":
        return "Coverage unknown", "Provide job duties and terms to assess overtime eligibility.", None
    if (len({r["date"] for r in times}) != len(times)
        or any(r["all_period_ot_recorded"] != "yes" or not r["worked_ot_hours_excluding_breaks"]
               or r["ordinary_workday"] != "yes" or not p["ot_start"] <= r["date"] <= p["ot_end"]
               for r in times)):
        return "Incomplete hours", "Confirm actual hours for the entire overtime period.", None
    hours = sum(Decimal(r["worked_ot_hours_excluding_breaks"]) for r in times)
    rate = Decimal(k["basic_monthly_sgd"]) * 12 / (52 * 44) * Decimal("1.5")
    expected = hours * rate
    delta = expected - Decimal(p["ot_sgd"])
    if not delta:
        return "Amounts align", "The two overtime amounts agree.", 0
    return "Review suggested", "Check whether a separate adjustment covers the difference before drawing a conclusion.", str(delta.quantize(Decimal("0.01")))


@app.post("/api/check")
def check(selection: Selection):
    k, times, p = pick("contracts", selection.contract), rows("timesheet"), pick("payslips", selection.slip)
    sample = (ROOT / "frontend/public/contract.txt").read_text(encoding="utf-8").strip()
    context = sample if selection.excerpt is None else selection.excerpt.strip()
    if not re.fullmatch(r"Worker SYN01 works 44 hours per week\. The monthly basic salary is SGD [0-9]{4}\.", context):
        raise HTTPException(422, "Use the synthetic contract template only.")
    try:
        model, span = extract(context)
    except Exception as exc:
        raise HTTPException(503, "Model unavailable. Check model files or provider settings.") from exc
    if (not context.endswith("SGD " + k["basic_monthly_sgd"] + ".")
            or not re.fullmatch(r"(?:SGD\s*)?" + re.escape(k["basic_monthly_sgd"]) + r"\.?", span)):
        return dict(status="Extraction uncertain", action="Check the basic salary manually.", delta=None,
                    model=model, span=span, context=context)
    status, action, delta = reconcile(k, times, p)
    return dict(status=status, action=action, delta=delta, model=model, span=span, context=context)


@app.get("/api/health")
def health():
    return {"status": "ok"}
