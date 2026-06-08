import re


class SkillExtractor:

    SKILLS = [

        # Programming Languages
        "python", "java", "c", "c++", "c#", "javascript",
        "typescript", "go", "rust", "php", "ruby",

        # Databases
        "sql", "mysql", "postgresql", "mongodb",
        "oracle", "sqlite", "redis",

        # Data Science
        "pandas", "numpy", "matplotlib",
        "seaborn", "scikit-learn",

        # AI / ML
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "nlp",
        "computer vision",
        "tensorflow",
        "keras",
        "pytorch",
        "transformers",

        # Cloud
        "aws",
        "azure",
        "gcp",

        # DevOps
        "docker",
        "kubernetes",
        "jenkins",
        "git",
        "github",

        # Web Development
        "html",
        "css",
        "react",
        "angular",
        "node.js",
        "django",
        "flask",
        "fastapi",
        "streamlit",

        # Analytics
        "excel",
        "power bi",
        "tableau",

        # Big Data
        "hadoop",
        "spark",

        # Operating Systems
        "linux",

        # Concepts
        "oop",
        "rest api",
        "api"
    ]

    @classmethod
    def extract_skills(cls, text):

        text = text.lower()

        found = set()

        for skill in cls.SKILLS:

            pattern = r"\b" + re.escape(skill) + r"\b"

            if re.search(pattern, text):
                found.add(skill)

        return sorted(list(found))