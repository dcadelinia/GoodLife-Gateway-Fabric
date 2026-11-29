from typing import List, Dict, Any
from collections import Counter

class RiskTrendAnalyzer:
    """
    Aggregates historical RiskAssessmentRecord entries into longitudinal
    market trends, hazard frequency rankings, and corridor risk drift.
    """

    def summarize_market_trends(
        self, records: List[Dict[str, Any]], window_label: str = "90d"
    ) -> Dict[str, Any]:
        if not records:
            return {
                "window": window_label,
                "total_evaluations": 0,
                "hold_rate_pct": 0.0,
                "avg_composite_risk": 0.0,
                "top_cascading_hazards": [],
                "sector_breakdown": {},
            }

        total = len(records)
        holds = sum(1 for r in records if r.get("gate_status") == "HOLD_REVIEW")
        avg_risk = sum(float(r.get("composite_risk_score", 0.0)) for r in records) / total

        # Count most frequent secondary/cascading impacts across the market
        impact_counter: Counter = Counter()
        sector_scores: Dict[str, List[float]] = {}

        for r in records:
            sub = r.get("sub_sector", "unknown")
            sector_scores.setdefault(sub, []).append(float(r.get("composite_risk_score", 0.0)))
            for impact in r.get("triggered_impacts", []):
                impact_counter[impact["code"]] += 1

        sector_summary = {
            sub: {
                "sample_count": len(scores),
                "mean_risk_score": round(sum(scores) / len(scores), 4),
            }
            for sub, scores in sector_scores.items()
        }

        return {
            "window": window_label,
            "total_evaluations": total,
            "hold_rate_pct": round((holds / total) * 100.0, 2),
            "avg_composite_risk": round(avg_risk, 4),
            "top_cascading_hazards": [
                {"code": code, "occurrences": count}
                for code, count in impact_counter.most_common(5)
            ],
            "sector_breakdown": sector_summary,
  }
