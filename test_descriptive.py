import spacy
import textdescriptives as td

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Add TextDescriptives pipeline
nlp.add_pipe("textdescriptives/all")


# Load your bug report
with open("smart_report_tananaev-traccar-64783123.txt", "r") as f:
    text = f.read()

# Process with spaCy + TextDescriptives
doc = nlp(text)

# Print different metric groups
print("\n--- Readability Metrics ---")
print(doc._.readability)

print("\n--- Descriptive Statistics ---")
print(doc._.descriptive_stats)
