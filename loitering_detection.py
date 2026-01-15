import time

person_tracker = {}

def detect_loitering(person_id, location, threshold=600):
    current_time = time.time()

    if person_id not in person_tracker:
        person_tracker[person_id] = {
            "location": location,
            "start_time": current_time
        }
        return None

    duration = current_time - person_tracker[person_id]["start_time"]

    if duration > threshold:
        return {
            "type": "LOITERING",
            "confidence": 0.75,
            "duration_sec": int(duration)
        }

    return None
