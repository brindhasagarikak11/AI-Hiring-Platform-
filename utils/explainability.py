def explain_score(candidate):

    skills = ", ".join(candidate["skills"])

    explanation = (
        f"Candidate ranked high because of strong "
        f"skills in {skills} and high JD similarity score."
    )

    return explanation