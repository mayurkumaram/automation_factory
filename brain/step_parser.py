import re

def normalize_url(url: str) -> str:
    """
    Ensure URL has a valid scheme.
    """
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def extract_site_name(url: str) -> str:
    """
    Extract readable site name from URL.
    Example: https://www.youtube.com -> YouTube
    """
    url = url.replace("https://", "").replace("http://", "")
    url = url.replace("www.", "")
    return url.split(".")[0].capitalize()


def extract_search_term(goal_text: str) -> str:
    """
    Extract full search phrase from goal text.
    Example:
      'search for punjabi music and take screenshot'
      -> 'punjabi music'
    """

    goal_text = goal_text.lower()

    patterns = [
        r"search for (.+?)(?: and|,|$)",
        r"find (.+?)(?: and|,|$)",
        r"look for (.+?)(?: and|,|$)",
    ]

    for pattern in patterns:
        match = re.search(pattern, goal_text)
        if match:
            return match.group(1).strip()

    return "test"


def parse_goal_to_steps(goal_text: str, website_url: str):
    """
    Convert user goal text into SAFE, COMPLETE automation steps.
    This version permanently fixes:
    - incomplete searches
    - early screenshots
    """

    goal_text_lower = goal_text.lower()
    website_url = normalize_url(website_url)
    site_name = extract_site_name(website_url)
    search_term = extract_search_term(goal_text)

    steps = []
    step_number = 1

    # ---------------- STEP 1: OPEN WEBSITE ----------------
    steps.append({
        "step": step_number,
        "action": "open_website",
        "description": f"Open the website ({site_name})",
        "value": website_url
    })
    step_number += 1

    # ---------------- SEARCH FLOW ----------------
    if any(word in goal_text_lower for word in ["search", "find", "look for"]):

        # Enter search text
        steps.append({
            "step": step_number,
            "action": "enter_search_text",
            "description": f'Search for "{search_term}" on {site_name}',
            "value": search_term
        })
        step_number += 1

        # Submit search (implicit, always added)
        steps.append({
            "step": step_number,
            "action": "submit_search",
            "description": f"Submit the search on {site_name}"
        })
        step_number += 1

        # Wait for results (PERMANENT FIX)
        steps.append({
            "step": step_number,
            "action": "wait_for_results",
            "description": f"Wait for search results to load on {site_name}"
        })
        step_number += 1

    # ---------------- SCREENSHOT ----------------
    if "screenshot" in goal_text_lower or "ss" in goal_text_lower:
        steps.append({
            "step": step_number,
            "action": "take_screenshot",
            "description": f"Take screenshot of final page on {site_name}"
        })

    return steps
