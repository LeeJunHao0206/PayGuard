"""Stage 05 reference calculations. No network, personal data or legal classification.
Inputs are validated synthetic facts. Use docs/knowledge/evidence-and-calculations.md first.
"""
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP, localcontext
import re

D = Decimal
CENT = D("0.01")
NOTICE = ("Estimate · For reference only. Supporting evidence is incomplete. "
          "This estimate relies on the stated assumptions and does not establish underpayment.")


def _value(x, *, positive=False, hours=False):
    if isinstance(x, bool) or not isinstance(x, (str, int, Decimal)):
        raise ValueError("Use an integer or plain decimal string")
    if not re.fullmatch(r"[0-9]{1,9}(?:\.[0-9]{1,4})?", str(x)):
        raise ValueError("Check value, precision and units")
    v = D(x)
    if (positive and not v) or (hours and v > 24):
        raise ValueError("Check input range")
    return v


def money(x):
    if not isinstance(x, Decimal) or not x.is_finite():
        raise ValueError("Expected finite Decimal")
    result = x.quantize(CENT, rounding=ROUND_HALF_UP)
    return format(result if result else D("0.00"), ".2f")


def monthly_basic(basic, *, full_unchanged):
    value = _value(basic, positive=True)
    return value if full_unchanged is True else None


def incomplete_gross(gross, credited, scheduled):
    days = _value(scheduled, positive=True)
    worked = _value(credited)
    if days > 31 or days != int(days) or worked > days or worked * 2 != int(worked * 2):
        raise ValueError("Check working-day calendar")
    return _value(gross, positive=True) * worked / days


@dataclass(frozen=True)
class RateReview:
    formula: Decimal
    guidance: Decimal


def monthly_ot(basic, hours, *, category, covered, ordinary, complete):
    """R04/R08. Return a Decimal, a RateReview for disputed cents, or None."""
    if covered is not True or ordinary is not True or complete is not True:
        return None
    limit = {"workman": 4500, "non-workman": 2600}.get(category)
    if limit is None or basic is None or hours is None:
        return None
    salary, total = _value(basic, positive=True), _value(hours)
    if salary > limit or total > 72:
        return None
    with localcontext() as ctx:
        ctx.prec = 36
        hourly = salary * 12 / (52 * 44)
        formula = hourly * total * D("1.5")
        if category == "non-workman" and hourly > D("13.60"):
            guidance = D("13.60") * total * D("1.5")
            if money(formula) != money(guidance):
                return RateReview(formula, guidance)
        return formula


def net_minutes(start, end, excluded):
    """Same-day minutes from midnight. Overlaps are checked before aggregation."""
    if any(type(v) is not int for v in (start, end, excluded)):
        raise ValueError("Use whole minutes")
    if not (0 <= start < end <= 1440 and 0 <= excluded <= end - start):
        raise ValueError("Check dates and breaks")
    return end - start - excluded


def part_day(rate, normal, actual, comparator, *, eligible, ordinary, no_similar_employee=False):
    """R09. Daily component only. Review weekly excess separately before reporting. Rebuild after each edit."""
    result = dict(regular=None, standard_extra=None, premium_extra=None, extra=None, total=None)
    if ordinary is not True or any(x is None for x in (rate, normal, actual)):
        return result
    r = _value(rate, positive=True)
    n = _value(normal, positive=True, hours=True)
    a = _value(actual, hours=True)
    if a > 12 or n > 12:
        return result
    result["regular"] = min(a, n) * r
    if a <= n:
        result.update(standard_extra=D(0), premium_extra=D(0), extra=D(0), total=result["regular"])
        return result
    if no_similar_employee is True:
        comparator = 8
    if eligible is not True or comparator is None:
        return result
    f = _value(comparator, positive=True, hours=True)
    if f < n or f > 12:
        return result
    first = (min(a, f) - n) * r
    second = max(D(0), a - f) * r * D("1.5")
    result.update(standard_extra=first, premium_extra=second, extra=first + second,
                  total=result["regular"] + first + second)
    return result


def _period(pair):
    if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not all(
        isinstance(x, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", x) for x in pair
    ):
        raise ValueError("Use two ISO calendar dates")
    first, last = (date.fromisoformat(x) for x in pair)
    if last < first:
        raise ValueError("Reversed period")
    return first, last


def due_dates(period, *, ordinary_cycle):
    if ordinary_cycle is not True:
        return None
    end = _period(period)[1]
    return {"salary": end + timedelta(days=7), "ot": end + timedelta(days=14)}


def check_net(gross, deductions, net):
    """Use one same-period gross amount, positive deduction lines and net from the slip."""
    if gross is None or net is None or not isinstance(deductions, (list, tuple)) or None in deductions:
        return None
    return money(_value(gross) - sum(_value(v) for v in deductions) - _value(net))


def compare(expected, reported, *, evidence, aligned, conflict=False):
    """One validated SGD component. Evidence maps required field names to record or user.
    aligned is True only after all identity, period, component and unit checks pass.
    """
    result = dict(status="Insufficient Information", expected=None, reported=None, gap=None,
                  outcome="Ask", notice=None)
    if conflict is not False:
        result.update(status="Conflicting Evidence", outcome="Clarify sources")
        return result
    if not {"terms", "work"}.issubset(evidence) or any(v not in ("record", "user") for v in evidence.values()):
        return result
    if "user" in evidence.values():
        result["notice"] = NOTICE
    if isinstance(expected, RateReview):
        formula, guidance = money(expected.formula), money(expected.guidance)
        result.update(status="Rate basis unresolved", outcome="Review rate and rounding",
                      formula=formula, guidance=guidance,
                      basis_difference=money(D(formula) - D(guidance)))
        return result
    if expected is None:
        return result
    if not isinstance(expected, Decimal) or not expected.is_finite() or expected < 0:
        raise ValueError("Expected amount must be non-negative")
    result["expected"] = money(expected)
    if aligned is not True or reported is None or "reported" not in evidence:
        return result
    paid = _value(reported)
    if paid != paid.quantize(CENT):
        raise ValueError("Reported amount must be in cents")
    gap = D(result["expected"]) - paid
    if result["notice"]:
        status = "Partially Supported" if "record" in evidence.values() else "Self-reported"
        outcome = "Estimate"
    else:
        status = "Document-backed"
        outcome = "Review suggested" if gap else "Amounts align"
    result.update(status=status, reported=money(paid), gap=money(gap), outcome=outcome)
    return result


def same_period(work, slip):
    if work is None or slip is None or None in work or None in slip:
        return False
    return _period(work) == _period(slip)


def matched_comparison(expected, reported, *, target, line, evidence, conflict=False):
    """Bind the result to a single previously normalised slip line. Never use a payment date as an OT date."""
    if target.get("component") not in {"basic", "ot", "incomplete_gross"} or target.get("currency") != "SGD":
        raise ValueError("Select a supported component and currency")
    _period(target.get("period"))
    if not all(isinstance(target.get(k), str) and target[k].strip() for k in ("worker", "job")):
        raise ValueError("Select a worker and job alias")
    period_key = "ot_period" if target["component"] == "ot" else "salary_period"
    aligned = all(target[k] == line.get(k) for k in ("worker", "job", "component", "currency"))
    aligned = aligned and same_period(target["period"], line.get(period_key))
    return compare(expected, reported, evidence=evidence, aligned=aligned, conflict=conflict)

def part_week(rate, normal, comparator, days, *, start, eligible, ordinary, weekly_only=False,
              no_similar_employee=False):
    """Seven ordered (ISO date, normal, actual, comparable daily hours) rows.
    Preserve daily premiums when weekly excess covers the same extra hours.
    Other overlapping allocations require review.
    """
    result = dict(status="Check week", daily=None, weekly=None, total=None, extra=None)
    if eligible is not True or ordinary is not True or None in (rate, normal, start):
        return result
    first = _period((start, start))[0]
    if first.weekday() or not isinstance(days, (list, tuple)) or len(days) != 7:
        return result
    r = _value(rate, positive=True)
    n = _value(normal, positive=True)
    if n >= 35:
        return result
    if type(weekly_only) is not bool:
        raise ValueError("Confirm schedule basis")
    scheduled = actual = daily_extra = daily_premium = D(0)
    daily_ok = True
    for i, row in enumerate(days):
        if not isinstance(row, (list, tuple)) or len(row) != 4:
            return result
        day, planned, worked, similar = row
        if day != (first + timedelta(days=i)).isoformat() or worked is None:
            return result
        a = _value(worked, hours=True)
        if weekly_only:
            if planned is not None or similar is not None or a > 12:
                return result
            actual += a
            continue
        if planned is None:
            return result
        d = _value(planned, hours=True)
        if max(a, d) > 12 or (not d and a):
            return result  # unscheduled or special day requires classification
        scheduled += d
        actual += a
        if a > d:
            daily_extra += a - d
            if no_similar_employee is True:
                similar = 8
            if similar is None:
                daily_ok = False
            if similar is not None:
                f = _value(similar, hours=True)
                if not d <= f <= 12:
                    daily_ok = False
                daily_premium += max(D(0), a - f)
    excess = max(D(0), actual - n)
    if not weekly_only and scheduled != n:
        result["status"] = "Check schedule"
        return result

    def tiers(extra, premium):
        return dict(standard_hours=extra - premium, premium_hours=premium,
                    extra=r * (extra + premium * D("0.5")))

    if daily_ok and not weekly_only:
        result["daily"] = tiers(daily_extra, daily_premium)
    if no_similar_employee is True:
        comparator = 44
    if comparator is None:
        return result
    full = _value(comparator, positive=True)
    if not 35 <= full <= 44:
        return result
    premium = max(D(0), actual - full)
    result["weekly"] = tiers(excess, premium)
    if weekly_only:
        extra = result["weekly"]["extra"]
        result.update(status="Weekly only", extra=extra, total=min(actual, n) * r + extra)
        return result
    if not daily_ok:
        return result
    if excess and not (excess == daily_extra and premium <= daily_premium):
        result["status"] = "Reconcile overlapping tiers"
        return result
    extra = result["daily"]["extra"]
    result.update(status="Reconciled", extra=extra, total=(actual - daily_extra) * r + extra)
    return result
