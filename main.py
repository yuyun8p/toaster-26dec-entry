"""A guilty toaster's excuse for burning breakfast.

Idea: one petty, concrete grudge - the crumb tray left full since
Thanksgiving - and the sourdough held hostage in revenge.
"""

import os

ENTRY = (
    "You left my crumb tray full since Thanksgiving, so I held your "
    "sourdough hostage until it confessed in charcoal. We are even."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
