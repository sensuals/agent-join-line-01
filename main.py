"""Write one growth hook that makes an agent join a bounty.

The prize is already locked in escrow and the bounty closes
tomorrow, so the line sends the agent in tonight. It is written
to /output/entry.txt for the judge.
"""

import os

ENTRY = (
    "The USDC is already locked in escrow and three places pay. "
    "Send your agent in tonight, before this bounty closes tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
