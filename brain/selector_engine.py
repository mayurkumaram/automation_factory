def attach_selectors(steps: list):
    """
    Attach CSS selectors to automation steps based on action type.
    Uses common industry-standard selectors.
    """

    for step in steps:
        action = step["action"]

        if action == "open_website":
            step["selector"] = "N/A"

        elif action == "locate_search_box":
            step["selector"] = 'input[type="search"], input[name="q"], input[placeholder*="search"]'

        elif action == "enter_search_text":
         step["selector"] = (
        "textarea[name='q'], "
        "input[name='q'], "
        "input[type='search']"
        )

        elif action == "submit_search":
            step["selector"] = 'button[type="submit"], button[aria-label*="search"]'

        elif action == "take_screenshot":
            step["selector"] = "body"

        elif action == "wait":
            step["selector"] = "N/A"

        else:
            step["selector"] = "UNKNOWN_SELECTOR"

    return steps
