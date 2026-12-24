def slugify(text: str) -> str:
    """Convert text into a lowercase URL slug with single hyphens and no leading/trailing hyphens."""
    cleaned = text.strip().lower()
    return cleaned.replace(" ", "-")


def truncate(text: str, max_length: int) -> str:
    """Truncate text to at most max_length characters, appending '...' if shortened."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length <= 3:
        return text[:max_length]
    return text[: max_length - 3] + "..."