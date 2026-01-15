def crowd_density(detections, area_m2=50):
    people = [d for d in detections if d["class"] == "person"]
    count = len(people)
    density = count / area_m2

    return {
        "people_count": count,
        "density": round(density, 2)
    }
