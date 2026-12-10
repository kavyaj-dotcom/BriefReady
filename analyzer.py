import re


def analyze_request(request_text):
    request_text = (request_text or "").strip()

    confirmed = []
    unclear = []
    missing = []
    deliverables = []
    questions = []

    if not request_text:
        return {
            "confirmed": [],
            "unclear": [],
            "missing": ["Project details"],
            "deliverables": [],
            "questions": ["What project would you like to create?"],
            "brief": "",
        }

    # Detect project types explicitly mentioned.
    project_types = [
        "website",
        "web app",
        "mobile app",
        "application",
        "logo",
        "dashboard",
    ]

    for project_type in project_types:
        match = re.search(
            rf"\b{re.escape(project_type)}\b",
            request_text,
            re.IGNORECASE,
        )

        if match:
            confirmed.append({"quote": match.group(0)})

    # Detect vague terms that may need clarification.
    vague_terms = [
        "modern",
        "quickly",
        "fast",
        "nice",
        "soon",
        "easy",
        "beautiful",
        "user-friendly",
        "simple",
        "multiple",
        "few",
        "many",
        "ASAP",
        "several",
    ]

    for term in vague_terms:
        match = re.search(
            rf"\b{re.escape(term)}\b",
            request_text,
            re.IGNORECASE,
        )

        if match:
            unclear.append({"quote": match.group(0)})

    # Check for pages or screens.
    # Only a numeric count (e.g., "3 pages" or "3-page") satisfies this check.
    pages_pattern = (
        r"\b\d+\s*[- ]?\s*(?:page|pages|screen|screens)\b"
    )

    pages_match = re.search(
        pages_pattern,
        request_text,
        re.IGNORECASE,
    )

    if pages_match:
        confirmed.append({"quote": pages_match.group(0)})
    else:
        missing.append("Pages or screens")
        questions.append("How many pages or screens are required?")

    # Capture named screens, such as "login screen" or "home screen".
    named_screen_pattern = (
      r"\b(?:login|home|profile|settings|registration|dashboard|"
        r"checkout|payment|booking|workout|progress|history|"
        r"notifications|schedule|subscription|about|contact|"
        r"menu|cart|search|analytics|calendar|reports)\s+screen\b"
    )

    named_screen_matches = re.finditer(
        named_screen_pattern,
        request_text,
        re.IGNORECASE,
    )

    for match in named_screen_matches:
        confirmed.append({"quote": match.group(0)})

    # Detect common features and functionality.
    feature_patterns = (
        r"\b(?:feature|features|functionality|menu|contact form|"
        r"booking|payment|search|login|gallery|checkout|"
        r"registration|profile|cart|workout plans?)\b"
    )

    if not re.search(feature_patterns, request_text, re.IGNORECASE):
        missing.append("Features or functionality")
        questions.append(
            "What features or functionality should the project include?"
        )

    # Detect common features and functionality.
    feature_patterns = (
        r"\b(?:feature|features|functionality|menu|contact form|"
        r"booking|payment|search|login|gallery|checkout|"
        r"registration|profile|cart|workout plans?)\b"
    )

    # Add explicitly mentioned features to confirmed requirements.
    feature_matches = re.finditer(
        feature_patterns,
        request_text,
        re.IGNORECASE,
    )

    for match in feature_matches:
        quote = match.group(0)

        # Avoid duplicate confirmed requirements.
        if not any(
            item["quote"].lower() == quote.lower()
            for item in confirmed
        ):
            confirmed.append({"quote": quote})

    # Ask about features only if none were detected.
    if not re.search(feature_patterns, request_text, re.IGNORECASE):
        missing.append("Features or functionality")
        questions.append(
            "What features or functionality should the project include?"
        )

    # Check for content or assets.
    content_patterns = (
        r"\b(?:content|assets|text|images|photos|pictures|"
        r"copy|provided|provide)\b"
    )

    if not re.search(content_patterns, request_text, re.IGNORECASE):
        missing.append("Content and assets")
        questions.append(
            "Who will provide the text, images, and other content?"
        )

    # Add a main deliverable based on the project type.
    if re.search(r"\bwebsite\b", request_text, re.IGNORECASE):
        deliverables.append({
            "text": "Create the website",
            "status": "To be confirmed",
        })
    elif re.search(
        r"\b(?:web app|mobile app|application)\b",
        request_text,
        re.IGNORECASE,
    ):
        deliverables.append({
            "text": "Create the application",
            "status": "To be confirmed",
        })
    elif re.search(r"\blogo\b", request_text, re.IGNORECASE):
        deliverables.append({
            "text": "Create the logo",
            "status": "To be confirmed",
        })
    elif re.search(r"\bdashboard\b", request_text, re.IGNORECASE):
        deliverables.append({
            "text": "Create the dashboard",
            "status": "To be confirmed",
        })

    # Add deliverables for features explicitly mentioned.
    feature_deliverables = [
        "menu",
        "contact form",
        "booking",
        "contact screen",
        "payment",
        "search",
        "login",
        "gallery",
        "checkout",
        "registration",
        "profile",
        "cart",
        "workout plans",
    ]

    for feature in feature_deliverables:
        if re.search(
            rf"\b{re.escape(feature)}\b",
            request_text,
            re.IGNORECASE,
        ):
            deliverable_text = f"Include {feature}"

            # Avoid adding the same deliverable more than once.
            if not any(
                item["text"] == deliverable_text
                for item in deliverables
            ):
                deliverables.append({
                    "text": deliverable_text,
                    "status": "Mentioned in request",
                })

    # Add every detected named screen as a deliverable.
    for match in re.finditer(
        named_screen_pattern,
        request_text,
        re.IGNORECASE,
    ):
        screen = match.group(0).lower()
        deliverable_text = f"Include {screen}"

        # Avoid adding the same deliverable more than once.
        if not any(
            item["text"] == deliverable_text
            for item in deliverables
        ):
            deliverables.append({
                "text": deliverable_text,
                "status": "Mentioned in request",
            })

    # Build the editable project brief.
    brief_lines = [
        "PROJECT BRIEF",
        "",
        "Original Request:",
        request_text,
        "",
        "Confirmed Requirements:",
    ]

    if confirmed:
        for item in confirmed:
            brief_lines.append(f"- {item['quote']}")
    else:
        brief_lines.append("- None detected")

    brief_lines.extend([
        "",
        "Unclear Requirements:",
    ])

    if unclear:
        for item in unclear:
            brief_lines.append(
                f"- {item['quote']} (needs clarification)"
            )
    else:
        brief_lines.append("- None detected")

    brief_lines.extend([
        "",
        "Missing Information:",
    ])

    if missing:
        for item in missing:
            brief_lines.append(f"- {item}")
    else:
        brief_lines.append("- None detected")

    brief_lines.extend([
        "",
        "Deliverables:",
    ])

    if deliverables:
        for item in deliverables:
            brief_lines.append(
                f"- {item['text']} ({item['status']})"
            )
    else:
        brief_lines.append("- To be confirmed")

    brief_lines.extend([
        "",
        "Questions for the Client:",
    ])

    if questions:
        for question in questions:
            brief_lines.append(f"- {question}")
    else:
        brief_lines.append("- None generated")

    brief = "\n".join(brief_lines)

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "deliverables": deliverables,
        "questions": questions,
        "brief": brief,
    }