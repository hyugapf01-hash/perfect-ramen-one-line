"""One-line recipe for the perfect bowl of ramen."""

LINE = "Simmer 1L chicken stock 15 min with ginger, garlic and scallion, stir in 2 tbsp soy, 1 tbsp miso and sesame oil, boil ramen 2 min, top with jammy egg, chashu and chili oil, and warm the bowl first."


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
