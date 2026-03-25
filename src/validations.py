def validate_data(data):
    for q in data["questions"]:
        if not q["marks"]:
            q["marks"] = "0"  # default fallback
    return data