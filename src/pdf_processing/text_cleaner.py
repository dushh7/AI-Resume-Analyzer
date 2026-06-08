import re

class TextCleaner:

    @staticmethod
    def clean_text(text):

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.lower().strip()