"""Synthetic Stage 05 development checks. Not a scored model evaluation."""
import csv
from datetime import date
from decimal import Decimal as D
from pathlib import Path
import pytest
import pay_reference as pay

REC = dict(terms="record", work="record", reported="record")
USER = dict.fromkeys(REC, "user")
DATA = Path(__file__).resolve().parents[1] / "docs" / "research"


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ot(basic, hours, category="non-workman", **kwargs):
    flags = dict(covered=True, ordinary=True, complete=True)
    return pay.monthly_ot(basic, hours, category=category, **{**flags, **kwargs})


def pt(actual, comparator, **kwargs):
    return pay.part_day(12, 4, actual, comparator, **{"ordinary": True, "eligible": True, **kwargs})


def test_records_and_independent_check():
    k1, k2 = rows("contracts")
    times = rows("timesheet")
    p1, p2 = rows("payslips")
    assert {x["worker"] for x in [k1, k2, p1, p2, *times]} == {"SYN01"}
    assert len(set(x["date"] for x in times)) == len(times) == 5
    assert all(x["ordinary_workday"] == x["all_period_ot_recorded"] == "yes"
               and x["requested_ot_hours_excluding_breaks"] == x["worked_ot_hours_excluding_breaks"]
               and x["period_start"] <= x["date"] <= x["period_end"] for x in times)
    total = sum(D(x["worked_ot_hours_excluding_breaks"]) for x in times)
    assert k1["part_iv_assumption"] == "covered" and total == 10
    result = ot(k1["basic_monthly_sgd"], total, k1["category"])
    assert result == 180
    for slip, expected in [(p1, "72.00"), (p2, None)]:
        ok = all(pay.same_period((t["period_start"], t["period_end"]),
                                 (slip["ot_start"], slip["ot_end"])) for t in times)
        report = pay.compare(result, slip["ot_sgd"], evidence=REC, aligned=ok)
        assert report["gap"] == expected
    # Cross-check from hour shortfall and the independently recorded MOM amounts.
    observations = rows("calculator-observations")
    assert D(observations[0]["observed_sgd"]) - D(observations[1]["observed_sgd"]) == 72
    assert (total - D(p1["ot_hours"])) * 18 == 72
    assert ot(k2["basic_monthly_sgd"], total, k2["category"]) is None


@pytest.mark.parametrize("salary,category,allowed", [
    (2600, "non-workman", True), ("2600.01", "non-workman", False),
    (4500, "workman", True), ("4500.01", "workman", False), (2000, "manager", False)])
def test_boundaries(salary, category, allowed):
    assert (ot(salary, 1, category) is not None) == allowed


def test_cap():
    review = ot(2600, 2)
    assert isinstance(review, pay.RateReview)
    assert review.guidance == D("40.80")
    assert pay.money(review.formula) == "40.91"
    assert ot(2600, 2, "workman") > D("40.80")


@pytest.mark.parametrize("flag", ["covered", "ordinary", "complete"])
@pytest.mark.parametrize("value", [None, False, "yes"])
def test_gate(flag, value):
    assert ot(2288, 10, **{flag: value}) is None


@pytest.mark.parametrize("hours", [None, 73])
def test_no_imputation_or_silent_truncation(hours):
    assert ot(2288, hours) is None


@pytest.mark.parametrize("actual,regular,extra", [(3,36,0),(4,48,0),(5,48,12),(8,48,48),(9,48,66)])
def test_part_day(actual, regular, extra):
    d = pt(actual, 8)
    assert (d["regular"], d["extra"], d["total"]) == (regular, extra, regular + extra)


def test_corrected_comparator():
    original = pt(9, 8)
    assert (original["standard_extra"], original["premium_extra"]) == (48, 18)
    for d in [pt(9, None), pt(9, 3), pt(9, 8, eligible=None)]:
        assert d["regular"] == 48
        assert all(d[k] is None for k in ("extra","total","premium_extra","standard_extra"))
        assert pay.compare(d["extra"], 66, evidence=REC, aligned=True)["gap"] is None
    assert pt(9, 8, ordinary=False)["regular"] is None


def test_daily_bands_do_not_pool():
    assert sum(pt(h, 8)["extra"] for h in [9, 7]) == 102
    assert sum(pt(h, 8)["extra"] for h in [8, 8]) == 96


@pytest.mark.parametrize("amount", [True, -1, "NaN", "Infinity", 0.1, "1e3", "2:30", "1,200"])
def test_invalid(amount):
    with pytest.raises(ValueError):
        ot(2288, amount)


def test_calendar():
    assert pay.monthly_basic(2288, full_unchanged=False) is None
    assert pay.monthly_basic(2288, full_unchanged=True) == 2288
    assert pay.incomplete_gross(2200, "10.5", 22) == 1050
    assert pay.due_dates(("2026-01-01","2026-01-31"), ordinary_cycle=True) == {
        "salary": date(2026,2,7), "ot": date(2026,2,14)}
    assert pay.due_dates(("2026-01-01","2026-01-31"), ordinary_cycle=False) is None
    with pytest.raises(ValueError):
        pay.incomplete_gross(2000, 23, 22)


def test_attendance():
    assert pay.net_minutes(540,1080,60) == 480
    with pytest.raises(ValueError):
        pay.net_minutes(540,600,90)
    with pytest.raises(ValueError):
        pay.net_minutes(1100,300,0)


def test_report():
    a = pay.compare(D(48),45,evidence=USER,aligned=True)
    b = pay.compare(D(48),45,evidence={**USER,"terms":"record"},aligned=True)
    assert (a["status"], b["status"]) == ("Self-reported","Partially Supported")
    assert a["notice"] == b["notice"] == pay.NOTICE and a["gap"] == b["gap"] == "3.00"
    for amount in [None, 0]:
        r = pay.compare(D(150), amount, evidence=REC, aligned=True)
        assert r["gap"] == (None if amount is None else "150.00")
        assert r["expected"] == "150.00"
    assert pay.compare(D(2000),2050,evidence=REC,aligned=True)["gap"] == "-50.00"
    assert pay.compare(D("0.10")*3,"0.30",evidence=REC,aligned=True)["outcome"] == "Amounts align"
    assert pay.compare(D(48),45,evidence=REC,aligned=True,conflict=True)["gap"] is None
    assert pay.compare(D(48),45,evidence={},aligned=True)["gap"] is None
    assert pay.money(D("10.005")) == "10.01"


def test_net_math_only():
    assert pay.check_net(1000,[40],960) == "0.00"
    assert pay.check_net(1000,[None],960) is None
    assert pay.check_net(1000,[40],950) == "10.00"


@pytest.mark.parametrize("change", [
    {"worker":"B"}, {"job":"B"}, {"currency":"USD"}, {"component":"basic"},
    {"ot_period":None}, {"ot_period":("2025-12-01","2025-12-31")}
])
def test_binding(change):
    period = ("2026-01-01","2026-01-31")
    target = dict(worker="A",job="A",currency="SGD",component="ot",period=period)
    line = dict(**target, salary_period=period, ot_period=period)
    def run():
        return pay.matched_comparison(D(180),108,target=target,line=line,evidence=REC)
    assert run()["gap"] == "72.00"
    line.update(change)
    assert run()["gap"] is None and run()["reported"] is None


@pytest.mark.parametrize("day", ["2026-02-29", "20260101", "2026-01-00"])
def test_bad_dates(day):
    with pytest.raises(ValueError):
        pay.due_dates((day, "2026-03-31"), ordinary_cycle=True)

@pytest.mark.parametrize("paid", ["40.80", "40.91", 39, None])
def test_rate_review_never_labels_underpayment(paid):
    period = ("2026-01-01", "2026-01-31")
    target = dict(worker="A", job="B", component="ot", currency="SGD", period=period)
    line = dict(**target, ot_period=period)
    report = pay.matched_comparison(ot(2600, 2), paid, target=target, line=line, evidence=REC)
    assert (report["formula"], report["guidance"], report["basis_difference"]) == ("40.91", "40.80", "0.11")
    assert report["gap"] is report["expected"] is report["reported"] is None


def test_rate_evidence_priority():
    def check(**kw):
        return pay.compare(ot(2600, 2), 40, aligned=False, **kw)
    assert "formula" not in check(evidence=REC, conflict=True)
    assert "formula" not in check(evidence={})
    assert check(evidence=USER)["notice"] == pay.NOTICE
    assert check(evidence=REC)["gap"] is None
    assert pay.money(ot(2600, "0.01")) == "0.20"
    assert ot(2600, 0) == 0


def week(work, **options):
    params = dict(start="2026-01-05", eligible=True, ordinary=True, normal=20,
                  rate=12, comparator=40)
    params.update(options)
    rows = [(f"2026-01-{i+5:02}", None if params.get("weekly_only") else (4 if i < 5 else 0),
             a, None if params.get("weekly_only") else 8) for i, a in enumerate(work)]
    params.setdefault("days", rows)
    return pay.part_week(**params)


@pytest.mark.parametrize("hours,extra,total", [
    (3, 0, 180), (4, 0, 240), (5, 60, 300), (8, 240, 480), (9, 330, 570),
    ("8.5", 285, 525)])
@pytest.mark.parametrize("weekly_only", [True, False])
def test_week_tiers(hours, extra, total, weekly_only):
    result = week([hours]*5+[0, 0], weekly_only=weekly_only)
    assert result["weekly"]["extra"] == result["extra"] == extra
    assert result["total"] == total
    assert (result["daily"] is None) == weekly_only


def test_overlap_and_correction():
    r = week([9, 4, 4, 4, 4, 0, 0])
    assert r["weekly"]["extra"] == 60 and r["daily"]["extra"] == 66
    assert r["extra"] == 66 and r["total"] == 306
    assert r["status"] == "Reconciled"
    r = week([9]*5+[0, 0], comparator=None)
    assert r["daily"]["extra"] == 330 and r["weekly"] is r["total"] is None
    r = week([6, 2, 4, 4, 4, 0, 0])
    assert r["weekly"]["extra"] == 0 and r["extra"] == 24 and r["total"] == 240


@pytest.mark.parametrize("change", [
    dict(normal=35), dict(normal=21), dict(comparator=34), dict(comparator=45),
    dict(eligible=False), dict(ordinary=None), dict(start="2026-01-06"),
    dict(days=[("2026-01-05", 4, 5, 8)]*7), dict(days=[]), dict(rate=None)])
def test_incomplete_week(change):
    assert week([5]*5+[0, 0], **change)["total"] is None


def test_week_missing_or_special_day():
    for value in (None, 13):
        assert week([value]*5+[0, 0])["total"] is None
    assert week([5]*6+[0])["total"] is None
    assert week([7]*5+[0, 0], comparator=35)["weekly"]["premium_hours"] == 0


def test_confirmed_absence_and_unknown_comparator():
    args = dict(rate=12, normal=4, actual=9, comparator=None,
                eligible=True, ordinary=True)
    assert pay.part_day(**args)["extra"] is None
    assert pay.part_day(**args, no_similar_employee=True)["extra"] == 66
    rows = [(f"2026-01-{i+5:02}", 4 if i < 5 else 0,
             9 if i == 0 else (4 if i < 5 else 0), None) for i in range(7)]
    assert week([], days=rows, comparator=None)["total"] is None
    result = week([], days=rows, comparator=None, no_similar_employee=True)
    assert result["extra"] == 66 and result["total"] == 306
