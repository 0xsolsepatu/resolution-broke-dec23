import os

TEXT = (
    "My resolution was fewer snacks; by 12:04 I'd stress-eaten the "
    "emergency biscuits I'd hidden from myself in November."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
