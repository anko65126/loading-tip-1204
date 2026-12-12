"""Write the loading-screen tip entry."""

import os

TIP = (
    "Tip: adulthood loads one chore at a time; finish the laundry and "
    "the inbox refills overnight, because the patch notes call that balance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
