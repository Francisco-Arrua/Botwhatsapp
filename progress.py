from datetime import datetime

activities = {}
scores = []

LEVELS = {
    "mal": 1,
    "normal": 2,
    "bien": 3,
    "muy bien": 4,
    "excelente": 5
}

def start_activity(activity_id, text):
    activities[activity_id] = {
        "text": text,
        "started_at": datetime.now(),
        "rated": False
    }

def rate_activity(level):
    if level in LEVELS:
        scores.append(LEVELS[level])
        return True
    return False

def daily_score():
    if not scores:
        return 0
    return round(sum(scores) / len(scores), 2)
