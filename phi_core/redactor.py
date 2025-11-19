def redact(text: str, detections):
    redacted = text
    offset = 0

    for d in detections:
        start, end = d["span"]
        placeholder = f"[REDACTED_{d['type'].upper()}]"

        redacted = (
            redacted[:start + offset]
            + placeholder
            + redacted[end + offset:]
        )
        offset += len(placeholder) - (end - start)

    return redacted
