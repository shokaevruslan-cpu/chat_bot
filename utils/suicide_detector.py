SUICIDE_WORDS = ["суицид", "повеситься", "покончить с собой", "не хочу жить", "умереть", "смерть", "самоубийство"]
AGGRESSION_WORDS = ["убью", "зарежу", "нападу", "ударю", "кровь", "насилие", "расчленю"]
GAMBLING_WORDS = ["казино", "ставки", "азарт", "играю", "рулетка", "покер", "букмекер", "слоты"]

def detect_risk(text: str):
    text = text.lower()
    for word in SUICIDE_WORDS:
        if word in text:
            return True, word, "self"
    for word in AGGRESSION_WORDS:
        if word in text:
            return True, word, "aggression"
    for word in GAMBLING_WORDS:
        if word in text:
            return True, word, "gambling"
    return False, "", None
