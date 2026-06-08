class RoleMatcher:

    ROLE_SKILLS = {

        "Data Scientist": [
            "python",
            "sql",
            "machine learning",
            "deep learning",
            "pandas",
            "numpy"
        ],

        "Data Analyst": [
            "sql",
            "excel",
            "power bi",
            "tableau",
            "python"
        ],

        "AI Engineer": [
            "python",
            "machine learning",
            "deep learning",
            "tensorflow",
            "pytorch"
        ],

        "Python Developer": [
            "python",
            "django",
            "flask",
            "git",
            "sql"
        ],

        "Machine Learning Engineer": [
            "python",
            "machine learning",
            "tensorflow",
            "pytorch",
            "docker"
        ]
    }

    @classmethod
    def match_role(cls, role, skills):

        required = cls.ROLE_SKILLS.get(role, [])

        matched = [
            skill
            for skill in required
            if skill in skills
        ]

        missing = [
            skill
            for skill in required
            if skill not in skills
        ]

        if len(required) > 0:
            score = int(
                (len(matched) / len(required)) * 100
            )
        else:
            score = 0

        return {
            "score": score,
            "matched": matched,
            "missing": missing
        }