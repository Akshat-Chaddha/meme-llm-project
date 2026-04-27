import random

def generate_caption(headline):
    h = headline.lower()

    # 🎯 AI-related jokes
    if "ai" in h:
        jokes = [
            ("learning coding for 6 months", "asking chatgpt for everything"),
            ("writing code myself", "copy paste from ai"),
            ("studying programming", "letting ai do assignment"),
            ("working hard", "working smart (using ai)"),
            ("debugging for hours", "asking ai once"),
        ]
        return random.choice(jokes)

    # 🎯 exam jokes
    if "exam" in h:
        jokes = [
            ("studying whole syllabus", "studying one night before"),
            ("preparing notes", "asking topper for pdf"),
            ("being serious all semester", "panic before exam"),
        ]
        return random.choice(jokes)

    # 🎯 job / life jokes
    if "job" in h:
        jokes = [
            ("working 9 to 5", "thinking about quitting daily"),
            ("saving money", "ordering food again"),
            ("career planning", "just going with flow"),
        ]
        return random.choice(jokes)

    # 🎯 default memes (fallback)
    jokes = [
        ("trying to be productive", "ending up scrolling reels"),
        ("starting early", "doing everything last minute"),
        ("being motivated", "losing motivation in 5 minutes"),
        ("planning life", "winging everything"),
    ]

    return random.choice(jokes)