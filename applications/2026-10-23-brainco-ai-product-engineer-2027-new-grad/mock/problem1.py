"""
Problem 1: Claims intake triage

We process insurance claims for a health plan. Each morning we get a batch of
raw claim records from a partner. Write a function that processes a batch and
decides what happens to each claim.

Rules from the operations team:
- Claims over $10,000 need a human reviewer.
- Claims submitted more than 90 days after the service date are late.
- MRI and surgery need a prior authorization.

Write triage(raw_claims). For every claim, it should tell the ops team what to
do with it and why.
"""

from datetime import date

raw_claims = [
    {"claim_id": "C001", "member_id": "M10", "amount": "1,250.00", "service_date": "2026-10-02", "submitted_date": "2026-10-20", "procedure": "MRI",          "prior_auth_id": "PA-77"},
    {"claim_id": "C002", "member_id": "M11", "amount": "$85",      "service_date": "2026-11-01", "submitted_date": "2026-11-03", "procedure": "office_visit", "prior_auth_id": None},
    {"claim_id": "C003", "member_id": "M10", "amount": "18000",    "service_date": "2026-06-15", "submitted_date": "2026-11-10", "procedure": "surgery",      "prior_auth_id": None},
    {"claim_id": "C004", "member_id": "",    "amount": "300",      "service_date": "2026-11-05", "submitted_date": "2026-11-06", "procedure": "lab",          "prior_auth_id": None},
    {"claim_id": "C002", "member_id": "M11", "amount": "$85",      "service_date": "2026-11-01", "submitted_date": "2026-11-04", "procedure": "office_visit", "prior_auth_id": None},
    {"claim_id": "C005", "member_id": "M12", "amount": "abc",      "service_date": "2026-11-07", "submitted_date": "2026-11-08", "procedure": "lab",          "prior_auth_id": None},
]

PROCEDURES_REQUIRING_AUTH = {"MRI", "surgery"}

# Spec (from Leo):
# - over $10k -> review | late (>90 days) -> deny | MRI/surgery without auth -> pend
# - repeated claim_id -> keep first, later copies are "duplicate"
# - missing member_id or unparseable amount/date -> "invalid", don't crash
# - several problems -> report all reasons, use the most severe decision
# - return one {claim_id, decision, reasons} per input record, in order

LATE_AFTER_DAYS = 90
REVIEW_OVER = 10_000
SEVERITY = ["invalid", "duplicate", "deny", "review", "pend", "approve"]  # most severe first


def parse_amount(s):
    """'$1,250.00' -> 1250.0. Raises ValueError if not a number."""
    return float(str(s).replace("$", "").replace(",", "").strip())


def check_rules(claim, amount, service_date, submitted_date):
    """Return (decision, reason) for every rule this claim breaks."""
    findings = []
    days_late = (submitted_date - service_date).days
    if days_late > LATE_AFTER_DAYS:
        findings.append(("deny", f"submitted {days_late} days after service (limit {LATE_AFTER_DAYS})"))
    if amount > REVIEW_OVER:
        findings.append(("review", f"amount ${amount:,.2f} over ${REVIEW_OVER:,}"))
    if claim["procedure"] in PROCEDURES_REQUIRING_AUTH and not claim.get("prior_auth_id"):
        findings.append(("pend", f"{claim['procedure']} requires prior authorization"))
    return findings


def decide(findings):
    """Most severe decision among findings, or 'approve' if none."""
    if not findings:
        return "approve"
    return min((d for d, _ in findings), key=SEVERITY.index)


def triage(raw_claims):
    results = []
    seen_ids = set()
    for claim in raw_claims:
        claim_id = claim.get("claim_id")

        if claim_id in seen_ids:
            results.append({"claim_id": claim_id, "decision": "duplicate",
                            "reasons": ["claim_id already processed in this batch"]})
            continue
        seen_ids.add(claim_id)

        if not claim.get("member_id"):
            results.append({"claim_id": claim_id, "decision": "invalid", "reasons": ["missing member_id"]})
            continue
        try:
            amount = parse_amount(claim["amount"])
            service_date = date.fromisoformat(claim["service_date"])
            submitted_date = date.fromisoformat(claim["submitted_date"])
        except ValueError as e:
            results.append({"claim_id": claim_id, "decision": "invalid", "reasons": [f"unparseable field: {e}"]})
            continue

        findings = check_rules(claim, amount, service_date, submitted_date)
        results.append({"claim_id": claim_id, "decision": decide(findings),
                        "reasons": [reason for _, reason in findings]})
    return results


if __name__ == "__main__":
    for r in triage(raw_claims):
        print(r)

    # quick tests
    assert triage([]) == []
    out = {r["claim_id"]: r["decision"] for r in triage(raw_claims[:4])}
    assert out == {"C001": "approve", "C002": "approve", "C003": "deny", "C004": "invalid"}
    assert [r["decision"] for r in triage(raw_claims)][4:] == ["duplicate", "invalid"]
    print("all tests passed")
