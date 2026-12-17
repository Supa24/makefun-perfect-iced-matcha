"""Iced matcha latte, every quantity in grams, melting ice already counted."""

import os

RECIPE = (
    "Sift 4g ceremonial matcha; whisk with 40g water at 80°C in a fast W motion "
    "until glossy, no lumps. Fill a glass with 120g ice and 150g cold whole milk; "
    "stir in 12g honey dissolved in 10g warm water. Pour the matcha slowly over "
    "a spoon's back to layer; stir once to drink. Tip: 80°C, never boiling—"
    "boiling makes matcha bitter, and the melting ice is already counted."
)


def emit(destination="/output/entry.txt"):
    assert 1 <= len(RECIPE) <= 500, "gate: 1 to 500 characters"
    folder = os.path.dirname(destination)
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    return destination


if __name__ == "__main__":
    emit()
