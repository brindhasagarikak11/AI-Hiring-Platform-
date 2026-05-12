def detect_keyword_stuffing(text):

    suspicious_words = [
        "python",
        "ai",
        "machine learning"
    ]

    flags = []

    for word in suspicious_words:

        count = text.count(word)

        if count > 15:
            flags.append(word)

    return flags