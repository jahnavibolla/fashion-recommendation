def preprocess(text):
    text = text.lower()

    gender = "women" if "woman" in text else "men" if "man" in text else ""
    occasion = "wedding" if "wedding" in text else "party" if "party" in text else "casual"
    style = "traditional" if "traditional" in text else "western"

    colors = ["red", "blue", "black", "gold", "white"]
    color = ""
    for c in colors:
        if c in text:
            color = c

    return f"{gender} {occasion} {style} {color}"