def greet(name: str) -> str:
    """Return a short greeting. Replace this module with your own code."""
    if not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name.strip()}"
