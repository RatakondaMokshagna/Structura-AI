def compute_confidence(structured_dict: dict) -> int:
    total_fields = len(structured_dict)
    filled = sum(
        1 for value in structured_dict.values()
        if value and value != "Not Clearly Mentioned"
    )

    return int((filled / total_fields) * 100)