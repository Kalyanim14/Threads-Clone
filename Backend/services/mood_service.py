def detect_mood(content):
    content = content.lower()

    study_keywords = [
        "study",
        "exam",
        "college",
        "python",
        "java",
        "leetcode"
    ]

    tech_keywords = [
        "react",
        "typescript",
        "flask",
        "ai",
        "coding"
    ]

    gaming_keywords = [
        "game",
        "valorant",
        "minecraft",
        "pubg"
    ]

    startup_keywords = [
        "startup",
        "business",
        "saas",
        "idea"
    ]

    if any(word in content for word in study_keywords):
        return "Study"

    if any(word in content for word in tech_keywords):
        return "Tech"

    if any(word in content for word in gaming_keywords):
        return "Gaming"

    if any(word in content for word in startup_keywords):
        return "Startup"

    return "General"