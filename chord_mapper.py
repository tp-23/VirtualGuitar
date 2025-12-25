print("chord_mapper loaded successfully")

CHORD_MAP = {
    "01000": "C",
    "01100": "G",
    "01001": "D",
    "11100": "E",
    "00000": "None"
}

def get_chord(fingers):
    if fingers is None:
        return None

    key = "".join(map(str, fingers))
    return CHORD_MAP.get(key, None)
