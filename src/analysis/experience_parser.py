import re
from datetime import datetime


class ExperienceParser:

    @staticmethod
    def extract_experience(text):

        text = text.lower()

        total_years = 0

        # --------------------------------
        # Pattern 1:
        # "3 years", "5 years experience"
        # --------------------------------

        matches = re.findall(
            r"(\d+)\+?\s*years?",
            text
        )

        if matches:

            total_years = max(
                map(int, matches)
            )

        # --------------------------------
        # Pattern 2:
        # 2022 - 2024
        # 2021 - Present
        # --------------------------------

        year_ranges = re.findall(
            r"(20\d{2})\s*[-–]\s*(20\d{2}|present)",
            text
        )

        calculated_years = 0

        current_year = datetime.now().year

        for start, end in year_ranges:

            start = int(start)

            if end == "present":

                end = current_year

            else:

                end = int(end)

            if end >= start:

                calculated_years += (
                    end - start
                )

        total_years = max(
            total_years,
            calculated_years
        )

        return {
            "years": total_years
        }