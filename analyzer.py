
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
            "questions": [
                "What project would you like to create?"
            ],
            "brief": "",
        }

    # Helper function to prevent duplicate entries.
    def add_unique(items, item, key="quote"):
        value = item[key].lower()

        if not any(
            existing[key].lower() == value
            for existing in items
        ):
            items.append(item)

    # -------------------------------------------------
    # 1. DETECT PROJECT TYPES
    # -------------------------------------------------

    project_types = [
        "website",
        "web application",
        "web app",
        "mobile application",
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
            add_unique(
                confirmed,
                {"quote": match.group(0)}
            )

    # -------------------------------------------------
    # 2. DETECT VAGUE REQUIREMENTS
    # -------------------------------------------------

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
        "attractive",
        "professional",
        "advanced",
        "interactive",
        "responsive",
        "intuitive",
        "powerful",
        "efficient",
        "creative",
        "elegant",
    ]

    for term in vague_terms:
        match = re.search(
            rf"\b{re.escape(term)}\b",
            request_text,
            re.IGNORECASE,
        )

        if match:
            add_unique(
                unclear,
                {"quote": match.group(0)}
            )

    # -------------------------------------------------
    # 3. DETECT PAGE OR SCREEN COUNT
    # -------------------------------------------------

    pages_pattern = (
        r"\b\d+\s*[- ]?\s*(?:pages?|screens?)\b"
    )

    pages_match = re.search(
        pages_pattern,
        request_text,
        re.IGNORECASE,
    )

    if pages_match:
        add_unique(
            confirmed,
            {"quote": pages_match.group(0)}
        )

    elif re.search(
        r"\b(?:multiple|several|many|few)\s+"
        r"(?:pages?|screens?)\b",
        request_text,
        re.IGNORECASE,
    ):
        missing.append(
            "Exact number of pages or screens"
        )

        questions.append(
            "You mentioned multiple pages or screens. "
            "How many are required?"
        )

    else:
        missing.append("Pages or screens")

        questions.append(
            "How many pages or screens are required?"
        )

    # -------------------------------------------------
    # 4. DETECT NAMED SCREENS
    # -------------------------------------------------

    named_screen_pattern = (
        r"\b(?:login|home|profile|settings|registration|"
        r"dashboard|checkout|payment|booking|workout|"
        r"progress|history|notifications|schedule|"
        r"subscription|about|contact|menu|cart|search|"
        r"analytics|calendar|reports|tasks?|admin|"
        r"user|support|feedback|review|attendance|"
        r"result|order|product|service|nutrition|"
        r"tracking|notification|message|chat|"
        r"subscription|billing)\s+screen\b"
    )

    named_screens = []

    for match in re.finditer(
        named_screen_pattern,
        request_text,
        re.IGNORECASE,
    ):
        screen = match.group(0)

        named_screens.append(screen)

        add_unique(
            confirmed,
            {"quote": screen}
        )

    # -------------------------------------------------
    # 5. DETECT FEATURES AND FUNCTIONALITY
    # -------------------------------------------------

    feature_groups = {

        "Login and authentication": [
            r"\blogin\b",
            r"\blog[\s-]?in\b",
            r"\bsign[\s-]?in\b",
            r"\bauthentication\b",
            r"\buser authentication\b",
        ],

        "User registration": [
            r"\bregistration\b",
            r"\bsign[\s-]?up\b",
            r"\bregister\b",
            r"\bcreate an account\b",
        ],

        "User profile management": [
            r"\buser profiles?\b",
            r"\bprofile management\b",
            r"\bprofiles?\b",
        ],

        "Dashboard": [
            r"\bdashboard\b",
            r"\badmin dashboard\b",
        ],

        "Task management": [
            r"\btask management\b",
            r"\btask tracking\b",
            r"\bmanage tasks?\b",
            r"\bto[\s-]?do lists?\b",
            r"\btasks?\b",
        ],

        "Calendar and scheduling": [
            r"\bcalendar\b",
            r"\bscheduling\b",
            r"\bschedule\b",
            r"\bevent management\b",
            r"\bappointments?\b",
        ],

        "Progress tracking": [
            r"\bprogress tracking\b",
            r"\btrack progress\b",
            r"\bprogress monitoring\b",
            r"\bprogress\b",
            r"\bperformance tracking\b",
        ],

        "Analytics and reports": [
            r"\banalytics\b",
            r"\banalysis\b",
            r"\breports?\b",
            r"\bstatistics\b",
            r"\bdata visualization\b",
        ],

        "Workout plans": [
            r"\bworkout plans?\b",
            r"\bfitness plans?\b",
            r"\bexercise plans?\b",
            r"\bworkouts?\b",
        ],

        "Nutrition tracking": [
            r"\bnutrition tracking\b",
            r"\btrack nutrition\b",
            r"\bmeal tracking\b",
            r"\bdiet tracking\b",
            r"\bmeal plans?\b",
            r"\bnutrition\b",
        ],

        "Payment processing": [
            r"\bpayment processing\b",
            r"\bpayments?\b",
            r"\bonline payments?\b",
            r"\bpayment gateway\b",
        ],

        "Payment gateway": [
            r"\bpayment gateway\b",
        ],

        "Booking system": [
            r"\bbooking\b",
            r"\breservations?\b",
        ],

        "Search functionality": [
            r"\bsearch functionality\b",
            r"\bsearch\b",
        ],

        "Contact form": [
            r"\bcontact forms?\b",
            r"\bcontact us form\b",
        ],

        "Gallery": [
            r"\bgalleries\b",
            r"\bgallery\b",
            r"\bphoto galleries\b",
            r"\bimage galleries\b",
        ],

        "Product listings": [
            r"\bproduct listings?\b",
            r"\bproduct catalog(?:ue)?\b",
            r"\blist of products\b",
        ],

        "Product management": [
            r"\bproduct management\b",
            r"\bmanage products\b",
            r"\bproducts?\b",
        ],

        "Shopping cart": [
            r"\bshopping carts?\b",
            r"\bcarts?\b",
        ],

        "Checkout": [
            r"\bcheckout\b",
        ],

        "Order tracking": [
            r"\border tracking\b",
            r"\btrack orders?\b",
            r"\border status\b",
            r"\border management\b",
        ],

        "Notifications": [
            r"\bnotifications?\b",
            r"\balerts?\b",
            r"\breminders?\b",
        ],

        "Messaging": [
            r"\bchat\b",
            r"\bmessaging\b",
            r"\bin-app messages?\b",
        ],

        "Feedback and reviews": [
            r"\bfeedback\b",
            r"\breviews?\b",
            r"\bratings?\b",
        ],

        "Menu": [
            r"\bmenu\b",
            r"\bfood menu\b",
        ],

        "Mobile responsiveness": [
            r"\bmobile responsive\b",
            r"\bresponsive design\b",
            r"\bmobile devices?\b",
            r"\bmobile friendly\b",
            r"\bworks? on mobile\b",
            r"\bphone friendly\b",
        ],

        "Content management": [
            r"\bcontent management\b",
            r"\bmanage content\b",
            r"\bcms\b",
        ],

        "File uploads": [
            r"\bfile uploads?\b",
            r"\bupload documents?\b",
            r"\bimage uploads?\b",
        ],

        "Attendance management": [
            r"\battendance\b",
            r"\battendance tracking\b",
        ],

        "General functionality": [
            r"\badvanced features?\b",
            r"\bfeatures?\b",
            r"\bfunctionality\b",
        ],
    }

    detected_features = []

    for feature, patterns in feature_groups.items():

        for pattern in patterns:

            match = re.search(
                pattern,
                request_text,
                re.IGNORECASE,
            )

            if match:

                detected_features.append({
                    "name": feature,
                    "quote": match.group(0),
                })

                break

    # Add detected features to confirmed requirements.
    for feature in detected_features:

        add_unique(
            confirmed,
            {"quote": feature["quote"]}
        )

    # -------------------------------------------------
    # 6. CHECK FUNCTIONALITY
    # -------------------------------------------------

    if not detected_features:

        missing.append("Features or functionality")

        questions.append(
            "What features or functionality should "
            "the project include?"
        )

    # -------------------------------------------------
    # 7. DETECT DEADLINE
    # -------------------------------------------------

    deadline_pattern = (
        r"\b(?:deadline|by|before|on)\b"
        r"|\b(?:today|tomorrow|this week|next week)\b"
        r"|\b(?:january|february|march|april|may|june|"
        r"july|august|september|october|november|"
        r"december)\b"
        r"|\b\d{1,2}[/-]\d{1,2}"
        r"(?:[/-]\d{2,4})?\b"
    )

    if not re.search(
        deadline_pattern,
        request_text,
        re.IGNORECASE,
    ):

        missing.append("Deadline")

        questions.append(
            "What is the expected deadline?"
        )

    # -------------------------------------------------
    # 8. DETECT CONTENT AND ASSETS
    # -------------------------------------------------

    content_patterns = (
        r"\b(?:content|assets|text|images|photos|"
        r"pictures|copy|provided|provide|"
        r"will supply|will send)\b"
    )

    if not re.search(
        content_patterns,
        request_text,
        re.IGNORECASE,
    ):

        missing.append("Content and assets")

        questions.append(
            "Who will provide the text, images, "
            "and other content?"
        )

    # -------------------------------------------------
    # 9. ADD MAIN PROJECT DELIVERABLE
    # -------------------------------------------------

    if re.search(
        r"\bwebsite\b",
        request_text,
        re.IGNORECASE,
    ):

        deliverables.append({
            "text": "Create the website",
            "status": "To be confirmed",
        })

    elif re.search(
        r"\b(?:web application|web app|mobile application|"
        r"mobile app|application)\b",
        request_text,
        re.IGNORECASE,
    ):

        deliverables.append({
            "text": "Create the application",
            "status": "To be confirmed",
        })

    elif re.search(
        r"\blogo\b",
        request_text,
        re.IGNORECASE,
    ):

        deliverables.append({
            "text": "Create the logo",
            "status": "To be confirmed",
        })

    elif re.search(
        r"\bdashboard\b",
        request_text,
        re.IGNORECASE,
    ):

        deliverables.append({
            "text": "Create the dashboard",
            "status": "To be confirmed",
        })

    # -------------------------------------------------
    # 10. ADD FEATURE DELIVERABLES
    # -------------------------------------------------

    for feature in detected_features:

        deliverable_text = f"Include {feature['name']}"

        if not any(
            item["text"].lower() == deliverable_text.lower()
            for item in deliverables
        ):

            deliverables.append({
                "text": deliverable_text,
                "status": "Mentioned in request",
            })

    # -------------------------------------------------
    # 11. ADD NAMED SCREEN DELIVERABLES
    # -------------------------------------------------

    for screen in named_screens:

        deliverable_text = f"Include {screen.lower()}"

        if not any(
            item["text"].lower() == deliverable_text.lower()
            for item in deliverables
        ):

            deliverables.append({
                "text": deliverable_text,
                "status": "Mentioned in request",
            })

    # -------------------------------------------------
    # 12. BUILD PROJECT BRIEF
    # -------------------------------------------------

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
            brief_lines.append(
                f"- {item['quote']}"
            )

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

    # -------------------------------------------------
    # 13. RETURN RESULTS
    # -------------------------------------------------

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "deliverables": deliverables,
        "questions": questions,
        "brief": brief,
    }
