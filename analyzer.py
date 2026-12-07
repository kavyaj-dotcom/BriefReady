import re


def analyze_request(request_text):
    """Analyze a project request using simple, deterministic rules."""

    request_text = request_text.strip()

    if not request_text:
        return {
            "confirmed": [],
            "unclear": [],
            "missing": ["Project details"],
        }

    confirmed = []
    unclear = []
    missing = []

    # Detect project types and preserve the exact wording from the request.
    project_types = [
        "website",
        "web app",
        "mobile app",
        "application",
        "logo",
        "dashboard",
    ]

    for project_type in project_types:
        pattern = rf"\b{re.escape(project_type)}\b"
        match = re.search(pattern, request_text, re.IGNORECASE)

        if match:
            exact_quote = match.group(0)
            confirmed.append({
                "text": exact_quote,
                "quote": exact_quote,
            })

    # Detect vague terms and preserve their exact wording.
    vague_words = [
        "modern",
        "quickly",
        "fast",
        "easy",
        "beautiful",
        "user-friendly",
    ]

    for word in vague_words:
        pattern = rf"\b{re.escape(word)}\b"
        match = re.search(pattern, request_text, re.IGNORECASE)

        if match:
            exact_quote = match.group(0)
            unclear.append({
                "text": exact_quote,
                "quote": exact_quote,
            })

    # Identify details that may be missing.
    if not re.search(
        r"\b(page|pages|screen|screens)\b",
        request_text,
        re.IGNORECASE,
    ):
        missing.append("Pages or screens")

    if not re.search(
        r"\b(feature|features|functionality)\b",
        request_text,
        re.IGNORECASE,
    ):
        missing.append("Features or functionality")

    if not re.search(
        r"\b(deadline|by|before|on)\b",
        request_text,
        re.IGNORECASE,
    ):
        missing.append("Deadline")

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
    }