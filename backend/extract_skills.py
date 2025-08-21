import spacy
from spacy.matcher import PhraseMatcher

# Load spaCy model once when module is imported
nlp = spacy.load("en_core_web_sm")

# Define skill list; extend as needed
SKILLS = [
    "Python", "Java", "C++", "SQL", "JavaScript", "FastAPI", "Django",
    "Machine Learning", "NLP", "Deep Learning", "React", "AWS", "Docker",
    "Kubernetes", "Git"
]

# Set up PhraseMatcher with skill patterns
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
patterns = [nlp.make_doc(skill) for skill in SKILLS]
matcher.add("SKILLS", patterns)

def extract_skills_spacy(text: str):
    """Extract skills from text using spaCy PhraseMatcher."""
    doc = nlp(text)
    matches = matcher(doc)
    found_skills = set()
    for _, start, end in matches:
        span = doc[start:end]
        found_skills.add(span.text)
    return list(found_skills)
