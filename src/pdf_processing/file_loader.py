import pdfplumber
from docx import Document


class FileLoader:

    @staticmethod
    def extract_text(file_path):

        try:

            # -------------------------
            # PDF
            # -------------------------

            if file_path.lower().endswith(".pdf"):

                text = ""

                with pdfplumber.open(file_path) as pdf:

                    for page in pdf.pages:

                        page_text = page.extract_text()

                        if page_text:

                            text += page_text + "\n"

                return text

            # -------------------------
            # TXT
            # -------------------------

            elif file_path.lower().endswith(".txt"):

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    return file.read()

            # -------------------------
            # DOCX
            # -------------------------

            elif file_path.lower().endswith(".docx"):

                document = Document(file_path)

                text = "\n".join(

                    paragraph.text

                    for paragraph in document.paragraphs

                )

                return text

            return ""

        except Exception as e:

            print(
                f"File Loading Error: {e}"
            )

            return ""