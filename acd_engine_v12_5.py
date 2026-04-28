from __future__ import annotations

from typing import Dict, List, Any


def get_v12_5_questions() -> List[str]:
    return [
        "When I have space to think, I process things internally before I speak.",
        "Time alone restores my clarity more than activity with others.",
        "I usually understand my own thoughts after reflection, not in real time conversation.",
        "When I feel safe, I become quieter and more inward rather than more expressive.",
        "My best thinking happens in stillness, not stimulation.",
        "I do not need frequent external feedback to know what I think.",
        "I naturally pause before responding.",
        "My truest self is less performative than my situational self.",
        "Depth of engagement matters more to me than breadth of contact.",
        "If no one pressured me to respond, I would process longer before speaking.",
        "I often protect important thoughts until they feel fully formed.",
        "I prefer inner clarity over immediate visibility.",

        "I notice patterns beneath behavior before I can explain them.",
        "I am drawn toward implications more than surface detail.",
        "I often sense where things are going before others do.",
        "My mind naturally connects people, events, and motives into a larger picture.",
        "Subtext often matters to me as much as the text itself.",
        "I am more interested in what something means than what it merely says.",
        "I think in trajectories, not isolated moments.",
        "I often feel that visible reality is only part of what is happening.",
        "I prefer interpretation and synthesis over collecting disconnected facts.",
        "I instinctively build models of what is happening underneath the surface.",
        "I look for patterns across situations rather than treating each moment as separate.",
        "I often notice recurring themes before others name them.",

        "I need inner alignment before a decision feels settled.",
        "If something violates my deeper sense of truth, it stays with me.",
        "I weigh meaning, principle, and consequence together when deciding.",
        "A decision can look successful and still feel wrong to me.",
        "Integrity matters to me even when it complicates outcomes.",
        "I can tolerate discomfort more easily than internal misalignment.",
        "I feel tension when truth and harmony pull in opposite directions.",
        "My judgments usually form inwardly before I explain them outwardly.",
        "I trust discernment more than social consensus.",
        "I care whether something is right, not only whether it works.",
        "My decisions usually reflect deeper values, not just visible outcomes.",
        "When I choose, I am trying to stay aligned with something deeper than convenience.",

        "Even if my outer life looks flexible, I keep an internal structure.",
        "I need a coherent framework to feel stable.",
        "I function best when life makes inner sense, even if it remains externally flexible.",
        "I do not need rigid systems, but I do need some form of structure.",
        "Too much ambiguity for too long drains me.",
        "I like understanding how things fit together.",
        "When something stays undefined, I begin internally organizing it.",
        "Coherence calms me more than spontaneity.",
        "I prefer life to have shape, even if not strict rules.",
        "When necessary, I can build order out of chaos.",

        "My first instinct is usually to understand before acting.",
        "I prefer influence that is precise rather than loud.",
        "I can be forceful, but it is not always my first move.",
        "I often shape situations by reading them before entering them.",
        "Presence can be as powerful as direct action.",
        "I do not have to dominate a room to influence it.",
        "My influence usually comes through timing and discernment.",
        "I usually assess before I assert.",
        "I can act decisively, but I want my action to fit the situation.",
        "My natural influence style is more measured than aggressive.",

        "Under stress, I become more guarded than usual.",
        "When pressure rises, I reveal less of myself.",
        "Stress makes me more controlled in what I say.",
        "When trust feels uncertain, I become more analytical.",
        "Under strain, I can become harder to read.",
        "Pressure narrows my focus.",
        "Stress reduces my patience for ambiguity.",
        "When wounded, I move toward precision more than openness.",
        "Under pressure, I trust fewer people with the full truth.",
        "Stress can make me appear colder than I actually feel.",

        "When things feel unstable, I become more self-protective.",
        "Pressure sharpens my internal boundaries.",
        "I do not show the same self to everyone.",
        "Trust changes how much of me becomes accessible.",
        "Emotional safety determines how transparent I become.",
        "Some people know a careful version of me, while a few know the deeper version.",
        "I can seem open while still protecting what matters most.",
        "If trust is uncertain, I instinctively hold something back.",
        "I reveal myself in layers rather than all at once.",
        "Being misunderstood makes me more guarded the next time.",

        "I need to feel safe before I become fully known.",
        "I watch whether people are trustworthy before I relax.",
        "My self-expression changes significantly depending on the relationship.",
        "I often protect depth with selectivity.",
        "I have learned how to become more strategic when vulnerability feels unsafe.",
        "There is a version of me that can detach quickly when needed.",
        "I can shift into a more structured or analytical mode under threat.",
        "Some of my strongest functioning developed through adaptation.",

        "When I make difficult choices, I think most about the long-term effect on people.",
        "Even when I must be firm, I care deeply how my decisions affect human dignity.",
        "I am more motivated by helping people flourish than by proving I am right.",
        "I care whether people feel seen, not only whether systems work.",
        "If a system is efficient but dehumanizing, I struggle to support it.",
        "Meaningful human impact energizes me more than control or victory.",
        "I naturally translate ideas into what they will mean for people.",
        "In conflict, I still care what the other person is carrying inside.",
        "I am driven as much by purpose and people as by precision and performance.",
        "At my best, I want outcomes that are both true and life-giving.",

        "Meaning clarifies me.",
        "When something deeply matters, I become more focused and integrated.",
        "Purpose helps me access my strongest self.",
        "I become more stable when my life feels aligned with meaning.",
        "Reflection helps me distinguish who I am from how I have adapted.",
        "Given enough safety and time, I return to a deeper and truer version of myself.",
    ]


def _normalize(raw: float, minimum: float, maximum: float) -> float:
    return round(((raw - minimum) / (maximum - minimum)) * 100, 1)


def _clamp(v: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return round(max(lo, min(hi, v)), 1)


def _band(score: float, low: str, mid: str, high: str) -> str:
    if score <= 34:
        return low
    if score <= 65:
        return mid
    return high


CORE_ARCHETYPE_MAP = {
    (1, 1, 1, 1, 0): "Insight Architect",
    (1, 1, 1, 1, 1): "Strategic Architect",
    (1, 1, 1, 0, 0): "Depth Navigator",
    (1, 1, 1, 0, 1): "Meaning Shaper",
    (1, 1, 0, 1, 0): "Emotional Architect",
    (1, 1, 0, 1, 1): "Relational Strategist",
    (1, 1, 0, 0, 0): "Depth Explorer",
    (1, 1, 0, 0, 1): "Connection Catalyst",
    (1, 0, 1, 1, 0): "Analytical Stabilizer",
    (1, 0, 1, 1, 1): "System Commander",
    (1, 0, 1, 0, 0): "Logical Adapter",
    (1, 0, 1, 0, 1): "Tactical Executor",
    (1, 0, 0, 1, 0): "Support Stabilizer",
    (1, 0, 0, 1, 1): "Operational Director",
    (1, 0, 0, 0, 0): "Responsive Supporter",
    (1, 0, 0, 0, 1): "Practical Operator",
    (0, 1, 1, 1, 0): "Vision Architect",
    (0, 1, 1, 1, 1): "Visionary Leader",
    (0, 1, 1, 0, 0): "Idea Explorer",
    (0, 1, 1, 0, 1): "Vision Catalyst",
    (0, 1, 0, 1, 0): "Relational Visionary",
    (0, 1, 0, 1, 1): "Influence Leader",
    (0, 1, 0, 0, 0): "Social Explorer",
    (0, 1, 0, 0, 1): "Energy Catalyst",
    (0, 0, 1, 1, 0): "Execution Planner",
    (0, 0, 1, 1, 1): "Execution Commander",
    (0, 0, 1, 0, 0): "Action Adapter",
    (0, 0, 1, 0, 1): "Rapid Executor",
    (0, 0, 0, 1, 0): "Service Planner",
    (0, 0, 0, 1, 1): "Operations Leader",
    (0, 0, 0, 0, 0): "Adaptive Supporter",
    (0, 0, 0, 0, 1): "Momentum Driver",
}

ADAPTIVE_ARCHETYPE_MAP = {
    (1, 1, 1): "Protective Strategist",
    (1, 1, 0): "Relational Guard",
    (1, 0, 1): "Mission-Driven Controller",
    (1, 0, 0): "Pressure-Hardened Self",
    (0, 1, 1): "Selective Integrator",
    (0, 1, 0): "Guarded Relational Self",
    (0, 0, 1): "Purpose-Stabilized Self",
    (0, 0, 0): "Low Protective Distortion",
}


def _core_archetype(orientation_internal, processing_pattern, judgment_principle, order_structured, agency_force, motivation_relational):
    adjusted_judgment = _clamp((judgment_principle * 0.65) + ((100 - motivation_relational) * 0.35))
    vals = [orientation_internal, processing_pattern, adjusted_judgment, order_structured, agency_force]
    mid_count = sum(40 <= v <= 60 for v in vals)
    if mid_count >= 4:
        return "Core Integrator"
    if mid_count >= 3 and processing_pattern > 50:
        return "Adaptive Integrator"
    if mid_count >= 3 and order_structured > 50:
        return "System Integrator"
    if mid_count >= 3 and motivation_relational > 60:
        return "Relational Integrator"
    code = (
        int(orientation_internal > 50),
        int(processing_pattern > 50),
        int(adjusted_judgment > 50),
        int(order_structured > 50),
        int(agency_force > 50),
    )
    return CORE_ARCHETYPE_MAP.get(code, "Adaptive Integrator")


def _adaptive_archetype(stress, trust_gating, adaptation, mission):
    code = (int(stress > 60), int(trust_gating > 60 or adaptation > 60), int(mission > 70))
    return ADAPTIVE_ARCHETYPE_MAP.get(code, "Low Protective Distortion")


def _mbti_style(orientation_internal, processing_pattern, judgment_principle, order_structured, motivation_relational):
    i_or_e = "I" if orientation_internal > 50 else "E"
    n_or_s = "N" if processing_pattern > 50 else "S"
    tf_score = (judgment_principle * 0.55) + ((100 - motivation_relational) * 0.45)
    t_or_f = "T" if tf_score > 50 else "F"
    j_or_p = "J" if order_structured > 50 else "P"
    return i_or_e + n_or_s + t_or_f + j_or_p


def _motivation_read(motivation_relational):
    if motivation_relational <= 34:
        return "system / accuracy weighted"
    if motivation_relational <= 65:
        return "balanced between people and system"
    return "people / human impact weighted"


def score_acd_v12_5(responses: List[int]) -> Dict[str, Any]:
    orientation_internal = _normalize(sum(responses[0:12]), 12, 84)
    processing_pattern = _normalize(sum(responses[12:24]), 12, 84)
    judgment_principle = _normalize(sum(responses[24:36]), 12, 84)
    order_structured = _normalize(sum(responses[36:46]), 10, 70)
    agency_force = _normalize(sum(responses[46:56]), 10, 70)
    stress = _normalize(sum(responses[56:66]), 10, 70)
    trust_gating = _normalize(sum(responses[66:76]), 10, 70)
    adaptation = _normalize(sum(responses[76:84]), 8, 56)
    motivation_relational = _normalize(sum(responses[84:94]), 10, 70)
    recovery = _normalize(sum(responses[94:100]), 6, 42)
    mission = recovery

    core_archetype = _core_archetype(orientation_internal, processing_pattern, judgment_principle, order_structured, agency_force, motivation_relational)
    adaptive_archetype = _adaptive_archetype(stress, trust_gating, adaptation, mission)
    core_adaptive_distance = _clamp((stress * 0.25) + (trust_gating * 0.25) + (adaptation * 0.30) - (mission * 0.10) - (recovery * 0.15) + 20)

    extraversion = _clamp(100 - orientation_internal)
    openness = _clamp((processing_pattern * 0.75) + (mission * 0.25))
    conscientiousness = _clamp((order_structured * 0.60) + (recovery * 0.20) + (agency_force * 0.20))
    agreeableness = _clamp((motivation_relational * 0.55) + ((100 - agency_force) * 0.15) + ((100 - judgment_principle) * 0.10) + 20)
    neuroticism = _clamp((stress * 0.55) + (trust_gating * 0.20) + (adaptation * 0.15) - (recovery * 0.20) + 10)

    mbti_guess = _mbti_style(orientation_internal, processing_pattern, judgment_principle, order_structured, motivation_relational)
    core_signature = "".join([
        _band(orientation_internal, "E", "X", "I"),
        _band(processing_pattern, "S", "B", "N"),
        _band(judgment_principle, "F", "D", "T"),
        _band(order_structured, "P", "M", "J"),
        _band(agency_force, "L", "U", "F"),
        _band(motivation_relational, "S", "M", "R"),
    ])

    tendencies = {
        "orientation": _band(orientation_internal, "externally engaged", "balanced", "internally anchored"),
        "processing": _band(processing_pattern, "concrete / evidence-first", "integrated", "pattern / meaning-first"),
        "decision": _band(judgment_principle, "impact and relational-weighted", "balanced evaluator", "principle and system-weighted"),
        "order": _band(order_structured, "adaptive / flexible", "balanced", "structured / organizing"),
        "agency": _band(agency_force, "measured / receptive", "balanced", "directive / forceful"),
        "motivation": _motivation_read(motivation_relational),
    }

    protective_patterns = []
    if trust_gating >= 65:
        protective_patterns.append({"name": "Relational Guarding", "description": "This person is likely selective about access, depth, and emotional exposure. Trust meaningfully governs how much of the real self is shown."})
    if stress >= 65 and trust_gating >= 60:
        protective_patterns.append({"name": "Hypervigilant Scanning", "description": "Stress and trust sensitivity together suggest a tendency to scan for inconsistency, hidden threat, or relational instability before fully relaxing."})
    if adaptation >= 65:
        protective_patterns.append({"name": "Adaptive Masking", "description": "This profile suggests the person may have learned to function effectively while concealing distress, vulnerability, or the deeper self."})
    if recovery <= 40 and trust_gating >= 60:
        protective_patterns.append({"name": "Self-Containment", "description": "When depleted or uncertain, this person may become highly self-contained, relying on internal control more than co-regulation."})
    if mission >= 70 and stress >= 60:
        protective_patterns.append({"name": "Mission Compensation", "description": "Purpose may be used as a stabilizer when emotional conditions are less safe, which can be noble but also exhausting over time."})
    if not protective_patterns:
        protective_patterns.append({"name": "Low Protective Distortion", "description": "This profile does not strongly suggest trauma-shaped masking or rigid protective adaptation at the current scoring level."})

    return {
        "version": "12.5",
        "core_profile": {
            "core_signature": core_signature,
            "primary_archetype": core_archetype,
            "summary": f"The likely core identity reads as {core_archetype}. This suggests a person who is {tendencies['orientation']}, {tendencies['processing']} in thought, and {tendencies['decision']} in decision-making. Structure reads as {tendencies['order']}, influence reads as {tendencies['agency']}, and motivation reads as {tendencies['motivation']}. A core-vs-adaptive distance of {core_adaptive_distance} suggests that visible behavior may or may not fully match the deeper self, depending on trust, strain, and context.",
            "axes": {
                "orientation_internal": orientation_internal,
                "processing_pattern": processing_pattern,
                "judgment_principle": judgment_principle,
                "order_structured": order_structured,
                "agency_force": agency_force,
                "motivation_relational": motivation_relational,
            },
        },
        "adaptive_profile": {
            "primary_adaptive_archetype": adaptive_archetype,
            "stress": stress,
            "trust_gating": trust_gating,
            "adaptation": adaptation,
            "mission": mission,
            "recovery": recovery,
            "core_adaptive_distance": core_adaptive_distance,
            "interpretation": f"The adaptive layer reads as {adaptive_archetype}. Stress scores at {stress}, trust gating at {trust_gating}, adaptation at {adaptation}, mission at {mission}, and recovery at {recovery}. Taken together, this suggests how strongly the person may filter access, manage pressure, and rely on learned protection or competence when full vulnerability does not feel safe.",
        },
        "mbti_bridge": {
            "type_guess": mbti_guess,
            "note": "This MBTI-style resonance is an interpretive bridge, not a formal MBTI test result.",
            "dimensions": {
                "I_E": "I" if orientation_internal > 50 else "E",
                "N_S": "N" if processing_pattern > 50 else "S",
                "T_F": "T" if ((judgment_principle * 0.55) + ((100 - motivation_relational) * 0.45)) > 50 else "F",
                "J_P": "J" if order_structured > 50 else "P",
            },
        },
        "big5_bridge": {
            "note": "These Big Five-style estimates are derived from ACD scoring and should be used as directional traits, not laboratory-grade psychometrics.",
            "traits": {
                "Openness": openness,
                "Conscientiousness": conscientiousness,
                "Extraversion": extraversion,
                "Agreeableness": agreeableness,
                "Neuroticism": neuroticism,
            },
        },
        "protective_patterns": protective_patterns,
        "protective_patterns_note": "This section describes protective patterns and trauma-shaped tendencies. It is not a clinical diagnosis. It is a behavioral inference layer intended to help distinguish core identity from learned protection.",
        "domain_analysis": {
            "leadership": f"The core self is likely to lead through {tendencies['processing']}, {tendencies['agency']} influence, and {'quiet clarity' if orientation_internal > 50 else 'visible activation'}. Motivation reads as {tendencies['motivation']}, which means leadership may be shaped as much by human impact as by execution. The adaptive layer may increase control, precision, or guardedness under strain.",
            "romance": f"This profile suggests a strong need for trust, safety, and depth in close relationships. With trust gating at {trust_gating}, intimacy likely deepens through earned access rather than immediate transparency. Motivation around connection reads as {tendencies['motivation']}.",
            "friendship": "Friendships are likely shaped by selectivity, loyalty, and shared meaning. This person may prefer fewer but more significant relationships over broad casual contact. If stress rises, visible warmth may drop faster than actual care.",
            "parental": "As a parent or mentor, this person is likely to guide through insight, discernment, and long-term development. The adaptive layer may become more protective or internally burdened under pressure, especially when outcomes affect people they love.",
        },
        "strengths": [
            "Sees patterns and undercurrents that others may miss",
            "Capable of depth, discernment, and internal coherence",
            "Likely capable of meaningful loyalty and selective but strong trust",
            "Can integrate responsibility, meaning, and pressure more than others may realize",
        ],
        "watch_outs": [
            "May appear different across contexts because access to the inner self is gated",
            "Can become more guarded, analytical, or controlled when trust feels uncertain",
            "May carry more internal processing than others realize",
            "Protective patterns can be mistaken for personality if they remain unnamed",
        ],
    }
