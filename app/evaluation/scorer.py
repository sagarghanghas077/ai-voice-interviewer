def score_response(answer):
    score = min(len(answer) / 100, 10)
    return round(score, 2)
