import re

def extract_fields(text):
    data = {
        "questions": []
    }

    # Extract questions like "Q1", "Q2", etc.
    question_pattern = r"(Q\d+[\.\)]?.*?)(?=Q\d+|\Z)"
    matches = re.findall(question_pattern, text, re.DOTALL)

    for q in matches:
        # Extract marks (e.g., [5 marks])
        marks_match = re.search(r'(\d+)\s*marks', q, re.IGNORECASE)
        marks = marks_match.group(1) if marks_match else None

        data["questions"].append({
            "question_text": q.strip(),
            "marks": marks
        })

    return data