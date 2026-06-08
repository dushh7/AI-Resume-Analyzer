class ImprovementSuggester:

    @staticmethod
    def generate_recommendations(skills):

        skills = [skill.lower() for skill in skills]

        suggestions = []

        # -----------------------------
        # Programming
        # -----------------------------

        if "python" not in skills:
            suggestions.append(
                "Improve Python programming skills for better job opportunities."
            )

        # -----------------------------
        # Version Control
        # -----------------------------

        if "git" not in skills:
            suggestions.append(
                "Learn Git and GitHub for professional software development workflows."
            )

        # -----------------------------
        # Cloud
        # -----------------------------

        if "aws" not in skills:
            suggestions.append(
                "Gain cloud computing knowledge through AWS fundamentals."
            )

        # -----------------------------
        # DevOps
        # -----------------------------

        if "docker" not in skills:
            suggestions.append(
                "Learn Docker containerization to improve deployment skills."
            )

        # -----------------------------
        # Data Science
        # -----------------------------

        if (
            "machine learning" not in skills and
            "deep learning" not in skills
        ):
            suggestions.append(
                "Consider learning Machine Learning concepts to strengthen your AI profile."
            )

        # -----------------------------
        # Analytics
        # -----------------------------

        if (
            "power bi" not in skills and
            "tableau" not in skills
        ):
            suggestions.append(
                "Develop data visualization skills using Power BI or Tableau."
            )

        # -----------------------------
        # Databases
        # -----------------------------

        if (
            "sql" not in skills and
            "mysql" not in skills
        ):
            suggestions.append(
                "Improve database knowledge by learning SQL and relational databases."
            )

        # -----------------------------
        # Strong Resume
        # -----------------------------

        if len(skills) >= 15:

            suggestions.append(
                "Your resume demonstrates a strong technical foundation. Focus on showcasing projects and measurable achievements."
            )

        # -----------------------------
        # Empty Result Protection
        # -----------------------------

        if not suggestions:

            suggestions.append(
                "Excellent profile. Continue building advanced projects and industry certifications."
            )

        return suggestions