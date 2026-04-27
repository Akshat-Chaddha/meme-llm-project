from PIL import Image, ImageDraw, ImageFont
from src.generate_caption import generate_caption
import os
import random
import textwrap

# =========================
# FONT (IMPACT STYLE)
# =========================
def get_font(size):
    try:
        return ImageFont.truetype("impact.ttf", size)
    except:
        try:
            return ImageFont.truetype("C:/Windows/Fonts/arial.ttf", size)
        except:
            return ImageFont.load_default()


# =========================
# TEXT WRAP + DRAW
# =========================
def draw_text(draw, text, x, y, font):
    text = "\n".join(textwrap.wrap(text, width=18))

    for dx in [-2, -1, 0, 1, 2]:
        for dy in [-2, -1, 0, 1, 2]:
            draw.text((x+dx, y+dy), text, font=font, fill="black")

    draw.text((x, y), text, font=font, fill="white")


# =========================
# TEMPLATE SELECTION
# =========================
import random

def choose_template(headline):
    h = headline.lower()

    # PRIORITY CONDITIONS
    if "argument" in h or "vs" in h:
        return "templates/cat.jpg"

    elif "different ways" in h or "levels" in h:
        return "templates/galaxy_brain.jpg"

    elif "decision" in h or "choose" in h:
        return "templates/two_buttons.jpg"

    elif "ai" in h:
        return random.choice([
            "templates/drake.jpg",
            "templates/galaxy_brain.jpg"
        ])

    return random.choice([
        "templates/drake.jpg",
        "templates/cat.jpg",
        "templates/galaxy_brain.jpg"
    ])


# =========================
# HUMOR ENGINE (UPGRADED)
# =========================
def generate_funny_pair(headline):
    h = headline.lower()

    jokes = [
        ("going to gym", "taking mirror selfies"),
        ("starting early", "doing everything last night"),
        ("saving money", "ordering food again"),
        ("watching lecture", "playing at 2x speed"),
        ("being productive", "opening instagram"),
        ("learning skills", "watching reels"),
        ("studying seriously", "checking phone every 2 minutes"),
        ("working hard", "thinking about quitting"),
        ("planning life", "winging everything"),
    ]

    if "ai" in h:
        jokes = [
            ("learning coding", "asking ai everything"),
            ("writing code manually", "copy paste from ai"),
            ("debugging for hours", "asking ai once"),
        ]

    if "exam" in h:
        jokes = [
            ("studying whole syllabus", "studying one night before"),
            ("being prepared", "panic before exam"),
        ]

    top, bottom = random.choice(jokes)

    # random twist
    if random.random() > 0.7:
        bottom += " 😂"

    return top.upper(), bottom.upper()


# =========================
# DRAKE MEME
# =========================
def create_drake_meme(top, bottom):
    img = Image.open("templates/drake.jpg")
    draw = ImageDraw.Draw(img)

    font = get_font(36)
    width, height = img.size

    x = int(width * 0.55)

    draw_text(draw, "NO: " + top, x, int(height * 0.20), font)
    draw_text(draw, "YES: " + bottom, x, int(height * 0.70), font)

    return img


# =========================
# CAT MEME
# =========================
def create_cat_meme(top, bottom):
    img = Image.open("templates/cat.jpg")
    draw = ImageDraw.Draw(img)

    font = get_font(28)
    width, height = img.size

    draw_text(draw, top, 20, int(height * 0.75), font)
    draw_text(draw, bottom, int(width * 0.55), int(height * 0.75), font)

    return img


# =========================
# GALAXY BRAIN MEME
# =========================
def create_galaxy_brain_meme(headline):
    img = Image.open("templates/galaxy_brain.jpg")
    draw = ImageDraw.Draw(img)

    font = get_font(26)
    width, height = img.size

    stages = [
        "basic thinking",
        "learning",
        "advanced thinking",
        headline.upper()
    ]

    positions = [0.15, 0.35, 0.55, 0.75]

    for text, pos in zip(stages, positions):
        draw_text(draw, text, 20, int(height * pos), font)

    return img


# =========================
# MULTI-MEME GENERATION
# =========================
def create_meme(headline):
    template = choose_template(headline)

    results = []

    for i in range(3):  # 🔥 generate 3 memes
        top, bottom = generate_funny_pair(headline)

        if "drake" in template:
            img = create_drake_meme(top, bottom)

        elif "cat" in template:
            img = create_cat_meme(top, bottom)

        elif "galaxy_brain" in template:
            img = create_galaxy_brain_meme(headline)

        else:
            img = create_drake_meme(top, bottom)

        path = f"outputs/meme_{i}.png"
        os.makedirs("outputs", exist_ok=True)
        img.save(path)

        results.append(path)

    return results