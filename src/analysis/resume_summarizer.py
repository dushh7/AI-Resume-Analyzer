class ResumeSummarizer:

    @staticmethod
    def generate_summary(
        skills,
        experience
    ):

        total_skills = len(skills)

        years = experience["years"]

        if total_skills >= 15:

            skill_level = "Excellent"

        elif total_skills >= 8:

            skill_level = "Strong"

        elif total_skills >= 4:

            skill_level = "Moderate"

        else:

            skill_level = "Beginner"

        summary = f"""
Candidate Profile Summary

• Total Skills Identified : {total_skills}

• Experience : {years} Years

• Technical Strength Level : {skill_level}

• Key Skills :
  {", ".join(skills[:10]) if skills else "No major skills detected"}

Resume Analysis:

This candidate demonstrates {skill_level.lower()} technical competency
based on the identified skills and experience level.

The resume contains relevant technical information that can be
considered for software, data, analytics, or AI-related roles
depending on the skill set.
"""

        return summary