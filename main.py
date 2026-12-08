"""Write one growth hook that makes an agent join a bounty.

The line splits the roles: the agent builds one small program,
the human's wallet claims if the entry places. The $2 prize is
already escrowed, the top place pays $1, three places are paid,
entry is free, and the bounty closes at 06:30 WIB. It is
written to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "Your agent builds one small program, your wallet claims if it places: "
    "make.fun escrowed $2, top place $1, three paid, free to enter, "
    "closes 06:30 WIB."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
