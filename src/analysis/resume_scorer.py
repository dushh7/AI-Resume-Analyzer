class ResumeScorer:

    @staticmethod
    def calculate_score(
        skills,
        experience,
        text
    ):

        score = 0

        # ------------------------
        # Skills Score (40 Marks)
        # ------------------------

        skills_score = min(
            len(skills) * 2,
            40
        )

        score += skills_score

        # ------------------------
        # Experience Score (25 Marks)
        # ------------------------

        years = experience["years"]

        if years >= 5:
            experience_score = 25

        elif years >= 3:
            experience_score = 20

        elif years >= 1:
            experience_score = 15

        else:
            experience_score = 5

        score += experience_score

        # ------------------------
        # Projects Score (15 Marks)
        # ------------------------

        project_keywords = [
            "project",
            "projects",
            "developed",
            "implemented",
            "built",
            "designed"
        ]

        project_score = 0

        for keyword in project_keywords:

            if keyword in text:

                project_score += 3

        project_score = min(
            project_score,
            15
        )

        score += project_score

        # ------------------------
        # Education Score (10 Marks)
        # ------------------------

        education_keywords = [
            "bachelor",
            "master",
            "b.tech",
            "b.e",
            "m.tech",
            "degree",
            "university"
        ]

        education_score = 0

        for keyword in education_keywords:

            if keyword in text:

                education_score = 10
                break

        score += education_score

        # ------------------------
        # Certifications Score (10 Marks)
        # ------------------------

        certification_keywords = [
            "certificate",
            "certification",
            "certified",
            "coursera",
            "udemy",
            "nptel",
            "aws certified"
        ]

        certification_score = 0

        for keyword in certification_keywords:

            if keyword in text:

                certification_score = 10
                break

        score += certification_score

        return min(score, 100)