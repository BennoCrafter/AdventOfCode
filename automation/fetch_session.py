import browser_cookie3


def fetch_session() -> str | None:
    for browser in browser_cookie3.all_browsers:
        try:
            cookies = browser(domain_name="adventofcode.com")
        except Exception:
            continue

        session = next((c.value for c in cookies if c.name == "session"), None)
        if session:
            return session

    return None
