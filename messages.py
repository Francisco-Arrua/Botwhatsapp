from datetime import datetime

today = datetime.now().strftime("%A").lower()

WEEK_SCHEDULE = {
    today: [ {
            "time": "17:00",
            "text": "💪 Entrenar",
            "track": True,
            "feedback_after": 90
        },
        {
            "time": "17:40",
            "text": "🚿 Ducha",
            "track": False
        },
        {
            "time": "22:14",
            "text": "📚 Estudiar",
            "track": True,
            "feedback_after": 5
        },
    ]
}
