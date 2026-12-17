"""2030 prediction entry: writes the entry text to /output/entry.txt."""

# One line, under the 160-character gate.
ENTRY = "In 2030, my fridge will order oat milk at 3 a.m., my robot vacuum will judge the mess, and Grandma will still ask if the Wi-Fi is 'the internet box.'"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
