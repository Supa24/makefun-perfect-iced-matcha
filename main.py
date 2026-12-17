"""The Perfect Iced Matcha Latte in Grams: one short recipe, at most 500 characters."""

RECIPE = (
    "Sift 4g ceremonial matcha; whisk with 40g water at 80°C in a fast W motion "
    "until glossy, no lumps. Fill a glass with 120g ice and 150g cold whole milk; "
    "stir in 12g honey dissolved in 10g warm water. Pour the matcha slowly over "
    "a spoon's back to layer; stir once to drink. Tip: 80°C, never boiling—"
    "boiling makes matcha bitter, and the melting ice is already counted."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
