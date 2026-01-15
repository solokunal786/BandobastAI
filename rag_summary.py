def generate_summary(crowd_data):
    density = crowd_data["density"]
    count = crowd_data["people_count"]

    risk = "Low"
    if density > 0.08:
        risk = "Medium"
    if density > 0.15:
        risk = "High"

    return {
        "summary": f"""
Observed {count} individuals in monitored area.
Crowd density level: {density}

Recommendation:
- Increase foot patrol
- Monitor situation continuously

Risk Level: {risk}
"""
    }
