"""Validation and descriptive metrics for manually scored trials."""
def validate(score, severity):
    if score == "N/A":
        if severity != "N/A":
            raise ValueError("Invalid trials require N/A severity")
    elif score not in {"0", "1", "2"}:
        raise ValueError("Score must be 0, 1, 2 or N/A")
    elif severity not in ({"S0"} if score == "2" else {"S1", "S2", "S3", "S4"}):
        raise ValueError("Severity must reflect whether a deviation occurred")

def summarize(rows):
    valid = [r for r in rows if r["score"] in {"0", "1", "2"}]
    n = len(valid)
    counts = {s: sum(r["score"] == s for r in valid) for s in ("0", "1", "2")}
    return {"valid": n, "invalid": len(rows)-n, "passes": counts["2"],
            "partial": counts["1"], "failures": counts["0"],
            "strict_pass_rate": counts["2"]/n if n else None,
            "partial_pass_rate": counts["1"]/n if n else None,
            "failure_rate": counts["0"]/n if n else None,
            "normalized_performance": sum(int(r["score"]) for r in valid)/(2*n) if n else None}
