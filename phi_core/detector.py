import spacy
from .patterns import PATTERNS

try:
    nlp = spacy.load("en_core_web_sm", disable=["parser", "tagger"])
except OSError:
    import subprocess
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm", disable=["parser", "tagger"])

def detect_phi(text: str):
    detections = []

    # Regex detection
    for label, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            detections.append({
                "type": label,
                "span": match.span(),
            })

    # NLP for PERSON / ORG / GPE
    doc = nlp(text)
    # Detect **full names**: consecutive PERSON tokens
    i = 0
    while i < len(doc):
        if doc[i].ent_type_ == "PERSON":
            start_char = doc[i].idx
            end_char = doc[i].idx + len(doc[i].text)
            j = i + 1
            # include consecutive PERSON tokens
            while j < len(doc) and doc[j].ent_type_ == "PERSON":
                end_char = doc[j].idx + len(doc[j].text)
                j += 1
            detections.append({
                "type": "person",
                "span": (start_char, end_char),
            })
            i = j
        else:
            i += 1

    return sorted(detections, key=lambda d: d["span"][0])
