def generate_questions(candidate, jd):

    skills = candidate["skills"]

    questions = []

    for skill in skills:

        questions.append(
            f"Explain your experience in {skill}"
        )

        questions.append(
            f"What challenges did you face while using {skill}?"
        )

    questions.append(
        "Tell me about a difficult project you handled."
    )

    questions.append(
        "Why should we hire you for this role?"
    )

    return questions