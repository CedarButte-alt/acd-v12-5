from typing import Dict, Any, List

def _avg(values: List[float]) -> float:
    return round(sum(values) / len(values), 1) if values else 0.0

def _sim(a: float, b: float) -> float:
    return round(max(0.0, 100.0 - abs(a - b)), 1)

def compare_profiles_v12_5(profile_a: Dict[str, Any], profile_b: Dict[str, Any], context: str = "general") -> Dict[str, Any]:
    axes_a = profile_a.get("core_profile", {}).get("axes", {})
    axes_b = profile_b.get("core_profile", {}).get("axes", {})
    names = ["orientation_internal", "processing_pattern", "judgment_principle", "order_structured", "agency_force", "motivation_relational"]
    sims = [_sim(float(axes_a.get(name, 50.0)), float(axes_b.get(name, 50.0))) for name in names]
    final_score = _avg(sims)

    if final_score >= 85:
        band = "Exceptional fit"
    elif final_score >= 70:
        band = "Strong fit"
    elif final_score >= 55:
        band = "Conditional fit"
    elif final_score >= 40:
        band = "High-friction fit"
    else:
        band = "Poor fit"

    stress_gap = abs(float(profile_a.get("adaptive_profile", {}).get("stress", 50.0)) - float(profile_b.get("adaptive_profile", {}).get("stress", 50.0)))
    trust_gap = abs(float(profile_a.get("adaptive_profile", {}).get("trust_gating", 50.0)) - float(profile_b.get("adaptive_profile", {}).get("trust_gating", 50.0)))
    distance_gap = abs(float(profile_a.get("adaptive_profile", {}).get("core_adaptive_distance", 50.0)) - float(profile_b.get("adaptive_profile", {}).get("core_adaptive_distance", 50.0)))
    motivation_gap = abs(float(axes_a.get("motivation_relational", 50.0)) - float(axes_b.get("motivation_relational", 50.0)))

    friction = []
    if stress_gap > 20:
        friction.append("Stress thresholds appear meaningfully different, so one person may feel pressured sooner than the other.")
    if trust_gap > 20:
        friction.append("Trust gating differs noticeably, which can create mismatched expectations around openness and pacing.")
    if distance_gap > 20:
        friction.append("Core-vs-adaptive distance differs noticeably, so one person may show more of their real self more consistently than the other.")
    if motivation_gap > 20:
        friction.append("Motivation differs meaningfully, so one person may emphasize human impact while the other emphasizes system logic or execution.")
    if not friction:
        friction.append("No major structural friction flags stand out at the current scoring level.")

    return {
        "final_score": final_score,
        "fit_band": band,
        "summary": f"This {context} comparison reads as {band.lower()} based on core-axis fit, motivation alignment, stress-response distance, trust-gating alignment, and core-vs-adaptive gap.",
        "strengths": [
            "Core-axis similarity suggests meaningful overlap in baseline processing.",
            "The core vs adaptive split helps explain why visible behavior may not always match deeper intent.",
            "The motivation axis helps clarify whether this pair is driven more by people impact or system optimization.",
        ],
        "friction": friction,
        "advice": [
            "Name expectations directly rather than assuming shared intent equals shared communication style.",
            "Treat differences in stress response as design information, not moral failure.",
            "Move at the speed of trust, especially when one profile shows higher protective selectivity.",
        ],
    }
