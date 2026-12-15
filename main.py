"""One Line, Real Pain: Deploying on a Friday entry."""

LINE = (
    "I deployed on Friday so the bugs could have the whole weekend "
    "to settle in before introducing themselves on Monday."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
