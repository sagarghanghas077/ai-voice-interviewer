def detect_bias(answer):
    flags = []
    if "uh" in answer.lower():
        flags.append("speech_disfluency")
    return flags
