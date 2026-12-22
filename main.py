#!/usr/bin/env python3
"""Write a one-line excuse for wearing pajamas all day.

A sweet promise to a daughter, held hostage by one stubborn loose tooth.
"""

# The final line: setup first, punchline last.
EXCUSE = (
    "I promised my daughter we'd wear matching pajamas until her loose "
    "tooth fell out — it has survived two school terms and a trampoline."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
